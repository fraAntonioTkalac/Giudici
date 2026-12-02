import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * Configurazione Quartz 4 — Libro dei Giudici (Appunti d'Esame)
 *
 * Prima di pubblicare su GitHub Pages, aggiorna `baseUrl` con il tuo indirizzo
 * (es. "tuo-utente.github.io/giudici"), senza "https://".
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "Libro dei Giudici",
    pageTitleSuffix: " — Appunti SBF",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "it-IT",
    baseUrl: "fraantoniotkalac.github.io/Giudici",
    ignorePatterns: [
      "private",
      "templates",
      "Modelli",
      "Allegati",
      ".obsidian",
      "**/*.docx",
      "**/*.pdf",
      "**/*.pptx",
    ],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: {
        header: "Cormorant Garamond",
        body: "Source Sans 3",
        code: "IBM Plex Mono",
      },
      colors: {
        lightMode: {
          light: "#faf8f5",
          lightgray: "#e8e3db",
          gray: "#a89f91",
          darkgray: "#46423d",
          dark: "#231f1b",
          secondary: "#6b3a2b",
          tertiary: "#8c6244",
          highlight: "rgba(107, 58, 43, 0.10)",
          textHighlight: "#f6e58d88",
        },
        darkMode: {
          light: "#171615",
          lightgray: "#33302d",
          gray: "#78716c",
          darkgray: "#d6d3d1",
          dark: "#f5f2ed",
          secondary: "#d49a79",
          tertiary: "#a8876d",
          highlight: "rgba(212, 154, 121, 0.14)",
          textHighlight: "#b3920266",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "git", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
      Plugin.Latex({ renderEngine: "katex" }),
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
      // Disabilitato per build più rapide e piena compatibilità con il testo ebraico vocalizzato
      // Plugin.CustomOgImages(),
    ],
  },
}

export default config
