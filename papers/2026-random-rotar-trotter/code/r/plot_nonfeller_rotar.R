suppressPackageStartupMessages({
  library(ggplot2)
  library(grid)
})

resolve_out_pdf <- function() {
  args <- commandArgs(trailingOnly = FALSE)
  file_arg <- grep("^--file=", args, value = TRUE)
  if (length(file_arg) > 0L) {
    script_dir <- dirname(normalizePath(sub("^--file=", "", file_arg[1L]), mustWork = FALSE))
    paper_dir <- normalizePath(file.path(script_dir, "..", ".."), mustWork = FALSE)
    if (dir.exists(file.path(paper_dir, "manuscript"))) {
      fig_dir <- file.path(paper_dir, "manuscript", "figures")
      dir.create(fig_dir, recursive = TRUE, showWarnings = FALSE)
      return(file.path(fig_dir, "nonfeller_rotar_convergence.pdf"))
    }
  }
  if (dir.exists(file.path("..", "..", "manuscript"))) {
    fig_dir <- file.path("..", "..", "manuscript", "figures")
    dir.create(fig_dir, recursive = TRUE, showWarnings = FALSE)
    return(file.path(fig_dir, "nonfeller_rotar_convergence.pdf"))
  }
  if (dir.exists(file.path("papers", "2026-random-rotar-trotter", "manuscript"))) {
    fig_dir <- file.path("papers", "2026-random-rotar-trotter", "manuscript", "figures")
    dir.create(fig_dir, recursive = TRUE, showWarnings = FALSE)
    return(file.path(fig_dir, "nonfeller_rotar_convergence.pdf"))
  }
  stop("Could not resolve manuscript/figures directory from current working directory.")
}

sigma2_seq <- function(m) {
  if (m == 1L) return(1.0)
  c(1.0, 2^(seq_len(m - 1L) - 1.0))
}

delta_seq <- function(m) 0.5 / seq_len(m)

f_mix_std <- function(v, delta) {
  s <- sqrt(1.0 - delta^2)
  0.5 * pnorm((v - delta) / s) + 0.5 * pnorm((v + delta) / s)
}

summand_kappa_contrib <- function(delta, ratio, v_max = 12.0) {
  v_split <- 1.0 / ratio
  f_part1 <- function(v) v * (ratio * v) * abs(f_mix_std(v, delta) - pnorm(v))
  f_part2 <- function(v) v * abs(f_mix_std(v, delta) - pnorm(v))
  if (v_split >= v_max) {
    res <- integrate(f_part1, lower = 0.0, upper = v_max,
                     subdivisions = 500L, rel.tol = 1e-9, abs.tol = 1e-14, stop.on.error = FALSE)
    return(2.0 * res$value)
  }
  res1 <- integrate(f_part1, lower = 0.0, upper = v_split,
                    subdivisions = 500L, rel.tol = 1e-9, abs.tol = 1e-14, stop.on.error = FALSE)
  res2 <- integrate(f_part2, lower = v_split, upper = v_max,
                    subdivisions = 500L, rel.tol = 1e-9, abs.tol = 1e-14, stop.on.error = FALSE)
  2.0 * (res1$value + res2$value)
}

compute_kappa_m <- function(m) {
  s2 <- sigma2_seq(m)
  d <- delta_seq(m)
  b2 <- sum(s2)
  b_m <- sqrt(b2)
  contribs <- vapply(seq_len(m), function(j) {
    ratio <- sqrt(s2[j]) / b_m
    s2[j] * summand_kappa_contrib(d[j], ratio)
  }, numeric(1L))
  sum(contribs) / b2
}

compute_feller_m <- function(m) {
  s2 <- sigma2_seq(m)
  max(s2) / sum(s2)
}

# Exact 2^m Gaussian-mixture CDF difference F_m(x) - Phi(x) for cross-check (m <= 10)
cdf_diff_exact_mixture <- function(x_vec, m) {
  s2 <- sigma2_seq(m)
  b2 <- sum(s2)
  d <- delta_seq(m)
  vm <- sqrt(sum(s2 * (1.0 - d^2)) / b2)
  w <- sqrt(s2) * d / sqrt(b2)
  grid_list <- rep(list(c(-1.0, 1.0)), m)
  signs <- as.matrix(expand.grid(grid_list))
  mus <- as.numeric(signs %*% w)
  vapply(x_vec, function(x) mean(pnorm((x - mus) / vm)) - pnorm(x), numeric(1L))
}

# Machine-precision CDF difference F_m(x) - Phi(x) for arbitrary m >= 1
# Exploits smooth Gaussian component (v_m^2 >= 3/4) for super-exponential quadrature accuracy
precompute_cdf_diff_matrix <- function(m_max, x_vec) {
  n_t <- 1500L
  t_max <- 14.5
  dt <- t_max / n_t
  t_vec <- (seq_len(n_t) - 0.5) * dt
  sin_mat <- sweep(sin(outer(x_vec, t_vec)), 2L, t_vec, "/")
  exp_std <- exp(-0.5 * t_vec^2)

  diff_mat <- matrix(0.0, nrow = m_max, ncol = length(x_vec))
  for (m in seq_len(m_max)) {
    s2 <- sigma2_seq(m)
    b2 <- sum(s2)
    d <- delta_seq(m)
    vm2 <- sum(s2 * (1.0 - d^2)) / b2
    w <- sqrt(s2) * d / sqrt(b2)
    cos_prod <- apply(cos(outer(w, t_vec)), 2L, prod)
    phi_m <- exp(-0.5 * vm2 * t_vec^2) * cos_prod
    diff_mat[m, ] <- as.numeric(sin_mat %*% (phi_m - exp_std)) * (dt / pi)
  }
  diff_mat
}

# Cross-verify quadrature against exact 2^m Gaussian mixture at m = 2, 5, 8
x_check <- seq(0.1, 3.0, by = 0.35)
chk_mat <- precompute_cdf_diff_matrix(8L, x_check)
for (m_chk in c(2L, 5L, 8L)) {
  err <- max(abs(chk_mat[m_chk, ] - cdf_diff_exact_mixture(x_check, m_chk)))
  cat(sprintf("Exact 2^m mixture cross-check (m = %d): max abs error = %.3e\n", m_chk, err))
  stopifnot(err < 1e-13)
}

n_grid <- c(2L, 4L, 6L, 8L, 10L, 12L)
n_max <- max(n_grid)
m_max <- n_max + as.integer(qpois(1.0 - 1e-12, lambda = n_max))

kappa_m_all <- vapply(seq_len(m_max), compute_kappa_m, numeric(1L))
feller_m_all <- vapply(seq_len(m_max), compute_feller_m, numeric(1L))

x_pos <- seq(0.0, 4.0, length.out = 801L)
diff_mat_pos <- precompute_cdf_diff_matrix(m_max, x_pos)

kappa_rand_vec <- numeric(length(n_grid))
feller_rand_vec <- numeric(length(n_grid))
delta_exact_vec <- numeric(length(n_grid))
bound_thm2_vec <- numeric(length(n_grid))

for (idx in seq_along(n_grid)) {
  n_val <- n_grid[idx]
  m_vals <- seq(from = n_val, to = m_max)
  probs <- dpois(m_vals - n_val, lambda = n_val)
  probs <- probs / sum(probs)
  kappa_rand_vec[idx] <- sum(probs * kappa_m_all[m_vals])
  feller_rand_vec[idx] <- sum(probs * feller_m_all[m_vals])
  mix_diff <- as.numeric(probs %*% diff_mat_pos[m_vals, , drop = FALSE])
  delta_exact_vec[idx] <- max(abs(mix_diff))
  # Use 4.12 * kappa^{1/4} (or 2.19 when kappa <= 3.4e-3); plot global 4.12 * kappa^{1/4} as suggested
  bound_thm2_vec[idx] <- 4.12 * (kappa_rand_vec[idx]^0.25)
}

cat("\nExact random-index summary (nu_n = n + Poisson(n)):\n")
for (idx in seq_along(n_grid)) {
  cat(sprintf(
    "  n = %2d | Feller = %.3f | 4.12*kappa^(1/4) = %.4e | kappa_n = %.4e | kappa_rand = %.4e | Exact Delta = %.4e\n",
    n_grid[idx], feller_rand_vec[idx], bound_thm2_vec[idx],
    kappa_m_all[n_grid[idx]], kappa_rand_vec[idx], delta_exact_vec[idx]
  ))
}

df_rates <- data.frame(
  n = rep(n_grid, times = 5L),
  metric = factor(
    rep(c("bound", "feller", "kappa_n", "kappa_rand", "delta"), each = length(n_grid)),
    levels = c("bound", "feller", "kappa_n", "kappa_rand", "delta")
  ),
  value = c(bound_thm2_vec, feller_rand_vec, kappa_m_all[n_grid], kappa_rand_vec, delta_exact_vec)
)

pow_seq <- seq(-9L, 1L, by = 2L)
y_breaks <- 10^pow_seq
y_labels <- parse(text = paste0("10^", pow_seq))

metric_labels <- c(
  bound      = expression("Bound " * 4.12 * (kappa[nu[n]]^{"rand"})^{1/4}),
  feller     = expression("Random Feller (" * 1/2 * ")"),
  kappa_n    = expression("Non-random " * kappa[n]),
  kappa_rand = expression("Random " * kappa[nu[n]]^{"rand"}),
  delta      = expression("Exact " * Delta[nu[n]])
)

p_rates <- ggplot(df_rates, aes(x = n, y = value, color = metric,
                                linetype = metric, shape = metric)) +
  geom_line(linewidth = 0.72) +
  geom_point(size = 1.8) +
  scale_x_continuous(breaks = n_grid) +
  scale_y_log10(breaks = y_breaks, labels = y_labels, limits = c(1e-9, 3.0)) +
  scale_color_manual(
    values = c(bound = "#CC79A7", feller = "#D55E00", kappa_n = "#56B4E9",
               kappa_rand = "#0072B2", delta = "#009E73"),
    labels = metric_labels
  ) +
  scale_linetype_manual(
    values = c(bound = "dotdash", feller = "dashed", kappa_n = "dotted",
               kappa_rand = "solid", delta = "solid"),
    labels = metric_labels
  ) +
  scale_shape_manual(
    values = c(bound = 18L, feller = 4L, kappa_n = 15L, kappa_rand = 16L, delta = 17L),
    labels = metric_labels
  ) +
  guides(
    color    = guide_legend(ncol = 2L, byrow = TRUE),
    linetype = guide_legend(ncol = 2L, byrow = TRUE),
    shape    = guide_legend(ncol = 2L, byrow = TRUE)
  ) +
  labs(
    title = "(a) Exact decay vs. non-Feller barrier",
    x = expression("Index parameter " * n * " (" * E * "[" * nu[n] * "] = 2" * n * ")"),
    y = "Value (log scale)",
    color = NULL, linetype = NULL, shape = NULL
  ) +
  theme_bw(base_size = 9.5) +
  theme(
    plot.title = element_text(size = 9.8, face = "bold", hjust = 0.5),
    panel.grid.minor = element_blank(),
    legend.position = "bottom",
    legend.text = element_text(size = 7.0),
    legend.key.width = unit(1.05, "lines"),
    legend.key.height = unit(0.8, "lines"),
    legend.margin = margin(t = 0, r = 0, b = 0, l = 0),
    legend.box.margin = margin(t = -3, r = 0, b = 0, l = 0),
    plot.margin = margin(t = 5, r = 6, b = 4, l = 5)
  )

# Panel (b): Exact pointwise CDF residual 10^4 * (F_{nu_n}(x) - Phi(x)) for n = 2, 3, 4
x_full <- seq(-3.5, 3.5, length.out = 501L)
diff_mat_full <- precompute_cdf_diff_matrix(m_max, x_full)

n_res_grid <- c(2L, 3L, 4L)
res_list <- lapply(n_res_grid, function(nv) {
  m_vals <- seq(from = nv, to = m_max)
  probs <- dpois(m_vals - nv, lambda = nv)
  probs <- probs / sum(probs)
  res_vec <- as.numeric(probs %*% diff_mat_full[m_vals, , drop = FALSE])
  data.frame(
    x = x_full,
    curve = sprintf("n%d", nv),
    resid_scaled = 1e4 * res_vec
  )
})
df_resid <- do.call(rbind, res_list)
df_resid$curve <- factor(df_resid$curve, levels = c("n2", "n3", "n4"))

res_labels <- c(
  n2 = expression(italic(n) == 2 ~ "(" * Delta[nu[2]] == 1.93 %*% 10^-4 * ")"),
  n3 = expression(italic(n) == 3 ~ "(" * Delta[nu[3]] == 2.45 %*% 10^-5 * ")"),
  n4 = expression(italic(n) == 4 ~ "(" * Delta[nu[4]] == 3.08 %*% 10^-6 * ")")
)

p_resid <- ggplot(df_resid, aes(x = x, y = resid_scaled, color = curve, linetype = curve)) +
  geom_hline(yintercept = 0.0, color = "grey65", linewidth = 0.4) +
  geom_line(linewidth = 0.78) +
  scale_x_continuous(breaks = seq(-3, 3, by = 1), limits = c(-3.5, 3.5)) +
  scale_color_manual(
    values = c(n2 = "#009E73", n3 = "#0072B2", n4 = "#D55E00"),
    labels = res_labels
  ) +
  scale_linetype_manual(
    values = c(n2 = "solid", n3 = "dashed", n4 = "dotdash"),
    labels = res_labels
  ) +
  guides(color = guide_legend(ncol = 1L), linetype = guide_legend(ncol = 1L)) +
  labs(
    title = "(b) Exact CDF residuals",
    x = expression("Standardized threshold " * italic(x)),
    y = expression(10^4 %*% (italic(F)[nu[italic(n)]](italic(x)) - Phi(italic(x)))),
    color = NULL, linetype = NULL
  ) +
  theme_bw(base_size = 9.5) +
  theme(
    plot.title = element_text(size = 9.8, face = "bold", hjust = 0.5),
    panel.grid.minor = element_blank(),
    legend.position = "bottom",
    legend.text = element_text(size = 7.0),
    legend.key.width = unit(1.2, "lines"),
    legend.key.height = unit(0.8, "lines"),
    legend.margin = margin(t = 0, r = 0, b = 0, l = 0),
    legend.box.margin = margin(t = -3, r = 0, b = 0, l = 0),
    plot.margin = margin(t = 5, r = 5, b = 4, l = 6)
  )

out_pdf <- resolve_out_pdf()
pdf(out_pdf, width = 7.0, height = 3.45, useDingbats = FALSE)
tryCatch({
  grid.newpage()
  pushViewport(viewport(layout = grid.layout(nrow = 1L, ncol = 2L)))
  print(p_rates, vp = viewport(layout.pos.row = 1L, layout.pos.col = 1L))
  print(p_resid, vp = viewport(layout.pos.row = 1L, layout.pos.col = 2L))
}, finally = {
  dev.off()
})

cat("\nSaved publication figure:", out_pdf, "\n")
