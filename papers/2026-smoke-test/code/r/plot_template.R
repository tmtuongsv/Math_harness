# Publication-quality R plotting template for Smoke Test: Markov Inequality and Empirical Verification
suppressPackageStartupMessages(library(ggplot2))

out_pdf <- file.path("..", "..", "manuscript", "figures", "example_plot.pdf")
df <- data.frame(x = seq(-3, 3, length.out = 200))
df$y <- dnorm(df$x)

p <- ggplot(df, aes(x = x, y = y)) +
  geom_line(linewidth = 0.8) +
  theme_bw(base_size = 11) +
  labs(x = "x", y = "Density", title = "Standard Normal Density")

ggsave(out_pdf, plot = p, width = 5.5, height = 3.5)
cat("Saved:", out_pdf, "\n")
