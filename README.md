# Cash SMP – Website + Plugin

One plugin jar that contains both the website and the live data.

## Player heads
Run `python download_heads.py` once (needs internet). It saves every player's head into `src/main/resources/web/heads/`, and the site uses those files. If a head file is missing, the site falls back to mc-heads.net, then to a letter square.
If you host the site as plain files (Caddy / Cloudflare Pages), copy the whole `web` folder including `heads`.

## Build
Requires Java 17+ and Maven:

    mvn clean package

Put `target/CashSMPWebsite-1.0.0.jar` in your server's `plugins/` folder (Paper 1.21+), next to your CashSMP plugin.
Money is read straight from your CashSMP plugin's `plugins/CashSMP/playerdata/*.yml` files (the `balance` value). No Vault or PlaceholderAPI needed.

## Use
- `/startcashwebsite` → website changes from "Season 1 Coming Soon" to "Season 1 Has Started" (saved, survives restarts)
- `/stopcashwebsite` → back to "Coming Soon"
- Permission: `cashsmp.admin` (ops by default)

Website: `http://YOUR_SERVER_IP:8080` (change `port` in `plugins/CashSMPWebsite/config.yml`).
Money, kills, deaths and playtime update every 2 s on the server; the page refreshes every 5 s. Team totals = sum of that team's members' balances.

## Putting it on www.smp.cash
1. Buy `smp.cash` from a registrar (Namecheap, Cloudflare, etc.).
2. Add DNS `A` records for `@` and `www` pointing to your server's public IP.
3. Easiest HTTPS setup is Caddy on the same machine, with this Caddyfile:

       smp.cash, www.smp.cash {
           reverse_proxy localhost:8080
       }

   (Caddy gets the SSL certificate automatically. Open ports 80 and 443 in your firewall.)
4. If you're on shared Minecraft hosting that only gives you a game port, host the site on a small VPS instead.

## Editing players
Roster is in `config.yml` (the `???` slots from your image are left out — add e.g. `C: Name` under a team later and restart).
