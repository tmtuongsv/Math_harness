# Publication-quality R plotting template for Bridging Stochastic Darcy Flows and Reflected SDEs: Analytical Benchmarks, Fractional Extensions, and Dual Lagrangian--Feynman-Kac Approximations
suppressPackageStartupMessages(library(ggplot2))

out_pdf <- file.path("..", "..", "manuscript", "figures", "example_plot.pdf")
df <- data.frame(x = seq(-3, 3, length.out = 200))
df$y <- dnorm(df$x)

p <- ggplot(df, aes(x = x, y = y)) +
  geom_line(linewidth = 0.8) +
  theme_bw(base_size = 11) +
  theme(
    plot.title = element_text(hjust = 0.5),
    plot.subtitle = element_text(hjust = 0.5)
  ) +
  labs(x = "x", y = "Density", title = "Standard Normal Density")

ggsave(out_pdf, plot = p, width = 5.5, height = 3.5)
cat("Saved:", out_pdf, "\n")
