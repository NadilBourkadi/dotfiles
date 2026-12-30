-- Diffview configuration
-- Side-by-side branch diff and file history for code review

return {
  "sindrets/diffview.nvim",
  cmd = { "DiffviewOpen", "DiffviewFileHistory", "DiffviewClose" },
  keys = {
    { "<leader>gv", "<cmd>DiffviewOpen<CR>", desc = "Diff branch" },
    { "<leader>gh", "<cmd>DiffviewFileHistory %<CR>", desc = "File history" },
    { "<leader>gH", "<cmd>DiffviewFileHistory<CR>", desc = "Branch history" },
    {
      "<leader>gm",
      function() vim.cmd.DiffviewOpen(require("core.utils").default_branch()) end,
      desc = "Diff against default branch",
    },
    { "<leader>gc", "<cmd>DiffviewClose<CR>", desc = "Close diffview" },
  },
}
