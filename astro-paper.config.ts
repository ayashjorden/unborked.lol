import { defineAstroPaperConfig } from "./src/types/config";

export default defineAstroPaperConfig({
  site: {
    url: "https://unborked.lol/",
    title: "unborked.lol",
    description:
      "Hardware builds, homelab experiments, software notes, and occasional recipes — ideas worth borrowing.",
    author: "Jordan Bar",
    profile: "https://github.com/ayashjorden",
    ogImage: "default-og.jpg",
    lang: "en",
    timezone: "America/Los_Angeles",
    dir: "ltr",
  },
  posts: {
    perPage: 4,
    perIndex: 4,
  },
  features: {
    lightAndDarkMode: true,
    dynamicOgImage: true,
    showArchives: true,
    showBackButton: true,
    editPost: {
      enabled: true,
      url: "https://github.com/ayashjorden/unborked.lol/edit/main/",
    },
    search: "pagefind",
    toc: true,
  },
  socials: [
    { name: "github", url: "https://github.com/ayashjorden" },
    { name: "mail", url: "mailto:ping@unborked.lol" },
  ],
  shareLinks: [
    {
      name: "reddit",
      url: "https://www.reddit.com/submit?url=",
      linkTitle: "Share this post on Reddit",
    },
    {
      name: "hackernews",
      url: "https://news.ycombinator.com/submitlink?u=",
      linkTitle: "Share this post on Hacker News",
    },
    {
      name: "lobsters",
      url: "https://lobste.rs/stories/new?url=",
      linkTitle: "Share this post on Lobsters",
    },
    { name: "x", url: "https://x.com/intent/post?url=" },
    { name: "whatsapp", url: "https://wa.me/?text=" },
    { name: "telegram", url: "https://t.me/share/url?url=" },
    { name: "mail", url: "mailto:?subject=See%20this%20post&body=" },
  ],
});
