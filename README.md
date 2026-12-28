# FooDIE Restaurant Analytics — Menu & Price Tracker

Multi-restaurant menu price tracker, item analyzer, and dining analytics dashboard.

---

<!-- launch -->
## 🎬 Launch film

<p align="center">
  <a href="https://ranehal.github.io/FooDIE-RESTaurant-Analytics/launch.mp4"><img src=".github/media/launch.gif" width="100%" alt="FoodieEats launch film, silent preview. Select it to open the full film with sound."></a>
</p>

<p align="center">
  <b><a href="https://ranehal.github.io/FooDIE-RESTaurant-Analytics/">Open the live dashboard</a></b> ·
  <a href="https://ranehal.github.io/FooDIE-RESTaurant-Analytics/launch.mp4">Watch the full film with sound</a> (1080p, 20 s) ·
  <a href=".github/media/SPEC.md">Read the film spec</a>
</p>

Brutalist posters. No motion curves anywhere: cuts, steps and stamps on the beat.

## 🌐 The dashboard

<table>
  <tr>
    <td width="76%"><a href="https://ranehal.github.io/FooDIE-RESTaurant-Analytics/"><img src=".github/media/launch-desktop.jpg" alt="FoodieEats on a desktop screen"></a></td>
    <td width="24%"><a href="https://ranehal.github.io/FooDIE-RESTaurant-Analytics/"><img src=".github/media/launch-phone.jpg" alt="FoodieEats on a phone"></a></td>
  </tr>
</table>

Loud brutalist posters: thick borders, four flat colours. It adapts to desktop, tablet and phone.

In the data behind the film (20 August 2026 to 26 December 2026): **11,687** products, **3,497** with a price that moved, **1,130** at a real low. A price counts as a low only if it has been at least 3% and ৳1 higher before.

---

## 🛠️ Features & Architecture

- **Automated Price Tracking**: Scrapes live catalog prices and logs historical deltas.
- **Fast Interactive UI**: Clean, responsive frontend with search, filters, and movers panels.
- **Automated GitHub Pipeline**: Continuous scraping and daily snapshot deployments via GitHub Actions & Kaggle orchestrator.

## ⚡ Local Run Instructions

```bash
# Run the scraper entry point
python scraper.py

# Serve dashboard locally
python -m http.server 8000
```
