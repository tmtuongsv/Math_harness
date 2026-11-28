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
                     subdivisions = 500L, rel.tol = 1e-9, abs.tol = 1e-14)
    return(2.0 * res$value)
  }
  res1 <- integrate(f_part1, lower = 0.0, upper = v_split,
                    subdivisions = 500L, rel.tol = 1e-9, abs.tol = 1e-14)
  res2 <- integrate(f_part2, lower = v_split, upper = v_max,
                    subdivisions = 500L, rel.tol = 1e-9, abs.tol = 1e-14)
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

n_grid <- c(2L, 4L, 6L, 8L, 10L, 12L)
n_max <- max(n_grid)
m_max <- n_max + as.integer(qpois(1.0 - 1e-12, lambda = n_max))

kappa_m_all <- vapply(seq_len(m_max), compute_kappa_m, numeric(1L))
feller_m_all <- vapply(seq_len(m_max), compute_feller_m, numeric(1L))

cat("Exact non-random kappa_m (Example 1):\n")
for (m in seq(2L, 16L, by = 2L)) {
  cat(sprintf("  m = %2d | Feller = %.3f | kappa_m = %.8e\n",
              m, feller_m_all[m], kappa_m_all[m]))
}

kappa_rand_vec <- numeric(length(n_grid))
feller_rand_vec <- numeric(length(n_grid))
for (idx in seq_along(n_grid)) {
  n_val <- n_grid[idx]
  m_vals <- seq(from = n_val, to = m_max)
  probs <- dpois(m_vals - n_val, lambda = n_val)
  probs <- probs / sum(probs)
  kappa_rand_vec[idx] <- sum(probs * kappa_m_all[m_vals])
  feller_rand_vec[idx] <- sum(probs * feller_m_all[m_vals])
}

set.seed(2026L)
n_mc <- 20000L
delta_mc_vec <- numeric(length(n_grid))
w_n8 <- NULL

for (idx in seq_along(n_grid)) {
  n_val <- n_grid[idx]
  nu <- n_val + rpois(n_mc, lambda = n_val)
  max_k <- max(nu)
  s2 <- sigma2_seq(max_k)
  sd_vec <- sqrt(s2)
  b2_cum <- cumsum(s2)
  d_vec <- delta_seq(max_k)

  z_mat <- matrix(rnorm(n_mc * max_k), nrow = n_mc, ncol = max_k)
  r_mat <- matrix(sample(c(-1.0, 1.0), size = n_mc * max_k, replace = TRUE),
                  nrow = n_mc, ncol = max_k)
  x_mat <- sweep(z_mat, 2L, sd_vec * sqrt(1.0 - d_vec^2), "*") +
           sweep(r_mat, 2L, sd_vec * d_vec, "*")
  mask <- col(x_mat) <= nu
  s_nu <- rowSums(x_mat * mask)
  b_nu <- sqrt(b2_cum[nu])
  w <- s_nu / b_nu

  w_sorted <- sort(w)
  phi_w <- pnorm(w_sorted)
  ecdf_hi <- seq_len(n_mc) / n_mc
  ecdf_lo <- (seq_len(n_mc) - 1L) / n_mc
  delta_mc_vec[idx] <- max(abs(ecdf_hi - phi_w), abs(ecdf_lo - phi_w))

  if (n_val == 8L) w_n8 <- w
}

cat("\nRandom-index summary (nu_n = n + Poisson(n), n_mc = 20,000):\n")
for (idx in seq_along(n_grid)) {
  cat(sprintf("  n = %2d (E[nu]=%2d) | Feller_rand = %.3f | kappa_n = %.6e | kappa_rand = %.6e | Delta_emp = %.5f\n",
              n_grid[idx], 2L * n_grid[idx], feller_rand_vec[idx],
              kappa_m_all[n_grid[idx]], kappa_rand_vec[idx], delta_mc_vec[idx]))
}

df_rates <- data.frame(
  n = rep(n_grid, times = 4L),
  metric = factor(
    rep(c("feller", "delta", "kappa_n", "kappa_rand"), each = length(n_grid)),
    levels = c("feller", "delta", "kappa_n", "kappa_rand")
  ),
  value = c(feller_rand_vec, delta_mc_vec, kappa_m_all[n_grid], kappa_rand_vec)
)

log_range <- range(log10(df_rates$value), finite = TRUE)
pow_seq <- seq(floor(log_range[1L]), ceiling(log_range[2L]), by = 1L)
if (length(pow_seq) > 8L) {
  pow_seq <- seq(floor(log_range[1L]), ceiling(log_range[2L]), by = 2L)
}
y_breaks <- 10^pow_seq
y_labels <- parse(text = paste0("10^", pow_seq))

metric_labels <- c(
  feller     = expression("Random Feller ratio (" * 1/2 * ")"),
  delta      = expression("Empirical " * Delta[nu[n]]),
  kappa_n    = expression("Non-random " * kappa[n]),
  kappa_rand = expression("Random Rotar " * kappa[nu[n]]^{"rand"})
)

p_rates <- ggplot(df_rates, aes(x = n, y = value, color = metric,
                                linetype = metric, shape = metric)) +
  geom_line(linewidth = 0.75) +
  geom_point(size = 1.9) +
  scale_x_continuous(breaks = n_grid) +
  scale_y_log10(breaks = y_breaks, labels = y_labels) +
  scale_color_manual(
    values = c(feller = "#D55E00", delta = "#009E73", kappa_n = "#56B4E9", kappa_rand = "#0072B2"),
    labels = metric_labels
  ) +
  scale_linetype_manual(
    values = c(feller = "dashed", delta = "solid", kappa_n = "dotted", kappa_rand = "solid"),
    labels = metric_labels
  ) +
  scale_shape_manual(
    values = c(feller = 4L, delta = 17L, kappa_n = 15L, kappa_rand = 16L),
    labels = metric_labels
  ) +
  guides(
    color    = guide_legend(ncol = 2L, byrow = TRUE),
    linetype = guide_legend(ncol = 2L, byrow = TRUE),
    shape    = guide_legend(ncol = 2L, byrow = TRUE)
  ) +
  labs(
    title = "(a) Feller failure vs. Rotar decay",
    x = expression("Index parameter " * n * " (" * E * "[" * nu[n] * "] = 2" * n * ")"),
    y = "Metric value (log scale)",
    color = NULL, linetype = NULL, shape = NULL
  ) +
  theme_bw(base_size = 10) +
  theme(
    plot.title = element_text(size = 10, face = "bold", hjust = 0.5),
    panel.grid.minor = element_blank(),
    legend.position = "bottom",
    legend.text = element_text(size = 7.5),
    legend.key.width = unit(1.1, "lines"),
    legend.key.height = unit(0.85, "lines"),
    legend.margin = margin(t = 0, r = 0, b = 0, l = 0),
    legend.box.margin = margin(t = -3, r = 0, b = 0, l = 0),
    plot.margin = margin(t = 5, r = 7, b = 4, l = 5)
  )

x_grid <- seq(-3.5, 3.5, length.out = 401L)
ecdf_n8 <- ecdf(w_n8)
ks_n8 <- delta_mc_vec[which(n_grid == 8L)]

df_cdf <- data.frame(
  x = rep(x_grid, times = 2L),
  curve = factor(
    rep(c("normal", "empirical"), each = length(x_grid)),
    levels = c("normal", "empirical")
  ),
  cdf = c(pnorm(x_grid), ecdf_n8(x_grid))
)

cdf_labels <- c(
  normal    = expression("Standard normal " * Phi(italic(x))),
  empirical = expression("Empirical CDF of " * S[nu[8]] / B[nu[8]])
)

p_cdf <- ggplot(df_cdf, aes(x = x, y = cdf, color = curve, linetype = curve)) +
  geom_line(linewidth = 0.8) +
  annotate(
    "text",
    x = -3.35, y = 0.93, hjust = 0, vjust = 1, size = 2.85,
    label = sprintf("n = 8 (E[nu] = 16)\nEmp. KS = %.4f", ks_n8)
  ) +
  scale_x_continuous(breaks = seq(-3, 3, by = 1), limits = c(-3.5, 3.5)) +
  scale_y_continuous(breaks = seq(0, 1, by = 0.25), limits = c(0, 1)) +
  scale_color_manual(
    values = c(normal = "#0072B2", empirical = "#D55E00"),
    labels = cdf_labels
  ) +
  scale_linetype_manual(
    values = c(normal = "solid", empirical = "dashed"),
    labels = cdf_labels
  ) +
  guides(color = guide_legend(ncol = 1L), linetype = guide_legend(ncol = 1L)) +
  labs(
    title = expression(bold("(b) CDF comparison at ") * bolditalic(n) * bold(" = 8")),
    x = expression("Standardized random sum " * italic(x)),
    y = "Cumulative probability",
    color = NULL, linetype = NULL
  ) +
  theme_bw(base_size = 10) +
  theme(
    plot.title = element_text(size = 10, face = "bold", hjust = 0.5),
    panel.grid.minor = element_blank(),
    legend.position = "bottom",
    legend.text = element_text(size = 7.5),
    legend.key.width = unit(1.2, "lines"),
    legend.key.height = unit(0.85, "lines"),
    legend.margin = margin(t = 0, r = 0, b = 0, l = 0),
    legend.box.margin = margin(t = -3, r = 0, b = 0, l = 0),
    plot.margin = margin(t = 5, r = 5, b = 4, l = 7)
  )

out_pdf <- resolve_out_pdf()
pdf(out_pdf, width = 7.0, height = 3.3, useDingbats = FALSE)
tryCatch({
  grid.newpage()
  pushViewport(viewport(layout = grid.layout(nrow = 1L, ncol = 2L)))
  print(p_rates, vp = viewport(layout.pos.row = 1L, layout.pos.col = 1L))
  print(p_cdf,   vp = viewport(layout.pos.row = 1L, layout.pos.col = 2L))
}, finally = {
  dev.off()
})

cat("\nSaved publication figure:", out_pdf, "\n")
