#!/usr/bin/env python3
"""Generate 9 new pages and sync nav/footer across the site."""
from pathlib import Path

ROOT = Path("/agent")

NAV_LINKS = [
    ("index.html", "Home"),
    ("visit.html", "Visit"),
    ("watch.html", "Watch"),
    ("ministries.html", "Ministries"),
    ("events.html", "Events"),
    ("about.html", "About"),
]

FONTS = (
    'https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700'
    '&family=Public+Sans:wght@400;600;700&display=swap'
)


def nav(active: str) -> str:
    items = []
    for href, label in NAV_LINKS:
        cur = ' aria-current="page"' if href == active else ""
        items.append(f'        <a href="{href}"{cur}>{label}</a>')
    items.append(
        '        <a class="nav-cta" href="https://pushpay.com/g/upperroomgospel" '
        'target="_blank" rel="noopener">Give</a>'
    )
    return "\n".join(items)


def header(active: str) -> str:
    return f'''  <header class="site-header solid">
    <div class="header-inner">
      <a class="brand" href="index.html">
        <img src="assets/images/logo-gold.png" alt="Upper Room emblem">
        <span><strong>Upper Room</strong><small>Church of God in Christ</small></span>
      </a>
      <button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
      <nav class="site-nav" aria-label="Primary">
{nav(active)}
      </nav>
    </div>
  </header>'''


FOOTER = '''  <footer class="site-footer">
    <div class="footer-inner">
      <div>
        <p class="footer-brand">Upper Room COGIC</p>
        <p>3300 Idlewood Village Drive<br>Raleigh, NC 27610<br>(919) 829 6160</p>
      </div>
      <div>
        <h3>Visit</h3>
        <p>Sun 8:00 a.m. and 11:00 a.m.<br>Thu Bible Study 7:30 p.m.</p>
      </div>
      <div>
        <h3>Explore</h3>
        <p><a href="visit.html">Plan a visit</a><br><a href="watch.html">Watch</a><br><a href="events.html">Events</a><br><a href="ministries.html">Ministries</a><br><a href="https://upperroomnetwork.netlify.app/" target="_blank" rel="noopener">Network</a><br><a href="contact.html">Contact</a><br><a href="give.html">Giving options</a></p>
      </div>
      <div>
        <h3>Connect</h3>
        <div class="social">
          <a href="https://upperroomnetwork.netlify.app/" target="_blank" rel="noopener">Network</a>
          <a href="https://www.facebook.com/UpperRoomGospel/" target="_blank" rel="noopener">Facebook</a>
          <a href="https://www.youtube.com/channel/UCWzZoBg8BYxzktCR6RlvMBw" target="_blank" rel="noopener">YouTube</a>
          <a href="https://www.instagram.com/ur_cogic/" target="_blank" rel="noopener">Instagram</a>
          <a href="https://x.com/UpperRoomGospel" target="_blank" rel="noopener">X</a>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© Upper Room Church of God in Christ. All rights reserved.</span>
      <span>God First</span>
    </div>
  </footer>'''


def page(title: str, desc: str, active: str, body: str, extra_script: str = "") -> str:
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title.split("|")[0].strip()}">
  <meta property="og:description" content="{desc}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
  <link rel="icon" href="assets/images/logo-gold.png">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
{header(active)}

  <main id="main">
{body}
  </main>

{FOOTER}
  <script src="js/main.js"></script>
{extra_script}</body>
</html>
'''


LIGHTBOX_JS = '''  <div class="lightbox" id="flyer-lightbox" hidden>
    <div class="lightbox__inner">
      <button class="lightbox__close" type="button" aria-label="Close flyer">×</button>
      <img src="" alt="">
    </div>
  </div>
  <script>
    (function () {
      const lightbox = document.getElementById("flyer-lightbox");
      const lightboxImg = lightbox.querySelector("img");
      const closeBtn = lightbox.querySelector(".lightbox__close");
      function openLightbox(src, alt) {
        lightboxImg.src = src;
        lightboxImg.alt = alt || "";
        lightbox.hidden = false;
        document.body.style.overflow = "hidden";
        closeBtn.focus();
      }
      function closeLightbox() {
        lightbox.hidden = true;
        lightboxImg.src = "";
        document.body.style.overflow = "";
      }
      document.querySelectorAll("[data-lightbox]").forEach((link) => {
        link.addEventListener("click", (e) => {
          e.preventDefault();
          const img = link.querySelector("img");
          openLightbox(link.getAttribute("href"), img ? img.alt : "");
        });
      });
      closeBtn.addEventListener("click", closeLightbox);
      lightbox.addEventListener("click", (e) => { if (e.target === lightbox) closeLightbox(); });
      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && !lightbox.hidden) closeLightbox();
      });
    })();
  </script>
'''

pages = {}

pages["events.html"] = page(
    "Events | Upper Room COGIC",
    "Calendar of events at Upper Room COGIC including IMPACT weekend, weekly worship, and monthly outreach.",
    "events.html",
    '''    <header class="events-open">
      <h1>Calendar of events</h1>
      <p>IMPACT gatherings and weekly worship at Upper Room.</p>
    </header>

    <section class="event-feature reveal">
      <a class="flyer-link" href="assets/images/impact-remnant-rising.png" data-lightbox aria-label="View IMPACT Youth and Young Adult Weekend flyer larger">
        <img src="assets/images/impact-remnant-rising.png" width="1024" height="576" alt="IMPACT Youth and Young Adult Weekend, Remnant Rising, July 23rd through July 26th">
      </a>
      <div>
        <p class="event-meta">July 23rd through July 26th</p>
        <h2>IMPACT Youth and Young Adult Weekend</h2>
        <p>Remnant Rising, A Generation Convinced to Seek Him. Join Bishop Patrick L. Wooden Sr. and First Lady Pamela Wooden.</p>
        <p class="flyer-hint">Click the flyer to enlarge.</p>
        <div class="btn-row">
          <a class="btn btn-ink" href="youth-ministry.html">Weekend details</a>
          <a class="btn btn-gold" href="https://upperroom.ccbchurch.com/goto/forms/261/responses/new" target="_blank" rel="noopener">Youth Registration</a>
        </div>
      </div>
    </section>

    <section class="event-feature reveal">
      <a class="flyer-link" href="assets/images/impact-saturday-launch.png" data-lightbox aria-label="View Impact Saturday Launch flyer larger">
        <img src="assets/images/impact-saturday-launch.png" width="1024" height="682" alt="Impact Saturday at Launch Youth Outing, July 25, 11:00 a.m. to 1:00 p.m.">
      </a>
      <div>
        <p class="event-meta">Saturday, July 25 · 11:00 a.m. to 1:00 p.m.</p>
        <h2>Impact Saturday at Launch</h2>
        <p>Youth Outing during IMPACT Weekend. Part of Remnant Rising, July 23rd through July 26th.</p>
        <p class="flyer-hint">Click the flyer to enlarge.</p>
        <div class="btn-row">
          <a class="btn btn-ink" href="youth-ministry.html">Youth ministry</a>
          <a class="btn btn-gold" href="https://upperroom.ccbchurch.com/goto/forms/261/responses/new" target="_blank" rel="noopener">Youth Registration</a>
        </div>
      </div>
    </section>

    <section class="schedule-block reveal">
      <h2>Weekly schedule</h2>
      <table class="schedule-table">
        <thead>
          <tr><th>When</th><th>Event</th><th>Details</th></tr>
        </thead>
        <tbody>
          <tr><td>Every Sunday</td><td>Sunday Worship</td><td>8:00 a.m. and 11:00 a.m.</td></tr>
          <tr><td>Every Thursday</td><td>Bible Study</td><td>7:30 p.m. in the sanctuary</td></tr>
          <tr><td>Every Tuesday</td><td>Men’s Prayer</td><td>6:00 to 6:30 a.m. by conference call</td></tr>
          <tr><td>4th Tuesday</td><td>Men’s Bible Study</td><td>7:30 p.m. with Bishop Wooden</td></tr>
        </tbody>
      </table>
    </section>

    <section class="schedule-block reveal">
      <h2>Monthly outreach</h2>
      <table class="schedule-table">
        <thead>
          <tr><th>When</th><th>Event</th><th>Details</th></tr>
        </thead>
        <tbody>
          <tr><td>2nd Saturday</td><td>Community Food Bank</td><td>10:00 a.m. to 12:00 p.m.</td></tr>
          <tr><td>2nd Saturday</td><td>Men’s Shelter Service</td><td>5:30 to 7:30 p.m.</td></tr>
          <tr><td>3rd Saturday</td><td>Great Commission Outreach</td><td>Community canvassing</td></tr>
          <tr><td>2nd Tuesday</td><td>2nd Tuesday Night Sisters</td><td>7:00 p.m. women’s Bible study</td></tr>
        </tbody>
      </table>
    </section>

    <p class="events-note reveal">Questions about an event? Call <a href="tel:+19198296160">(919) 829 6160</a> or <a href="contact.html">contact the church office</a>.</p>
''',
    LIGHTBOX_JS,
)

pages["contact.html"] = page(
    "Contact | Upper Room COGIC",
    "Contact Upper Room COGIC in Raleigh for visits, prayer, and general inquiries.",
    "about.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Reach us</p>
        <h1>Contact us</h1>
        <p>We would love to hear from you. Reach out for visits, prayer, or general inquiries.</p>
      </div>
    </header>

    <section class="band">
      <div class="contact-panels">
        <article class="reveal">
          <h2>Service times</h2>
          <p>Sunday Worship at 8:00 a.m. and 11:00 a.m.<br>Thursday Bible Study at 7:30 p.m.</p>
        </article>
        <article class="reveal">
          <h2>Visit us</h2>
          <p>3300 Idlewood Village Drive<br>Raleigh, NC 27610<br><a href="tel:+19198296160">(919) 829 6160</a></p>
          <p style="margin-top:0.85rem;"><a class="text-link" href="https://maps.google.com/?q=3300+Idlewood+Village+Drive+Raleigh+NC+27610" target="_blank" rel="noopener">Open in Maps</a></p>
        </article>
        <article class="reveal">
          <h2>Office hours</h2>
          <p>Monday through Friday<br>8:30 a.m. to 5:00 p.m. Eastern</p>
        </article>
      </div>

      <div class="prayer reveal">
        <div>
          <p class="kicker">Prayer</p>
          <h2>Do you need prayer?</h2>
          <p>Share a request. Our team will lift it before the Lord.</p>
        </div>
        <form class="prayer-form" action="https://formsubmit.co/ajax/info@plwooden.org" method="POST">
          <input type="hidden" name="_subject" value="Upper Room contact and prayer request">
          <input type="hidden" name="_captcha" value="false">
          <label>Your name<input type="text" name="name" required autocomplete="name"></label>
          <label>Your email<input type="email" name="email" required autocomplete="email"></label>
          <label>Subject<input type="text" name="subject" required></label>
          <label>Your message<textarea name="message"></textarea></label>
          <button class="btn btn-ink" type="submit">Send message</button>
          <p class="form-note" aria-live="polite"></p>
        </form>
      </div>
    </section>
''',
)

pages["meet-bishop.html"] = page(
    "Meet Bishop Wooden | Upper Room COGIC",
    "Meet Bishop Patrick L. Wooden Sr., pastor of Upper Room Church of God in Christ in Raleigh.",
    "about.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Pastoral leadership</p>
        <h1>Bishop Patrick L. Wooden Sr.</h1>
        <p>Soul stirring gospel preacher and pastor of Upper Room for more than 38 years.</p>
      </div>
    </header>

    <section class="band">
      <div class="offset reveal">
        <div class="frame">
          <img src="assets/images/bishop.jpg" alt="Bishop Patrick L. Wooden Sr." width="1200" height="800">
        </div>
        <div class="copy">
          <p class="pull">“I love you enough to tell you the truth.”</p>
          <p class="byline">Bishop Patrick L. Wooden Sr.</p>
          <p style="margin-top:1.25rem;">Bishop Wooden is a soul stirring gospel preacher and an influential voice for God who courageously speaks about the moral and social issues of our day. He delivers a word that is biblically relevant and life changing without chasing what is popular or politically correct.</p>
          <p>He has pastored Upper Room for more than 38 years and leads with love, compassion, strength, and sincerity. He takes seriously his responsibility as a watchman on the wall, keeping the congregation informed so that none are deceived. In the community he is known as a voice for the voiceless.</p>
          <a class="btn btn-ink" href="watch.html">Hear him preach</a>
        </div>
      </div>
    </section>
''',
)

pages["meet-first-lady.html"] = page(
    "Meet First Lady Wooden | Upper Room COGIC",
    "Meet First Lady Pamela Wooden, director of the Women's Ministry at Upper Room COGIC.",
    "about.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Women’s Ministry</p>
        <h1>First Lady Pamela Wooden</h1>
        <p>Director of the Women’s Ministry and a devoted partner in ministry.</p>
      </div>
    </header>

    <section class="band">
      <div class="offset flip reveal">
        <div class="copy">
          <p class="kicker">The jewel of the ministry</p>
          <h2>Audacious leadership for women of faith</h2>
          <p>First Lady Pamela Wooden is a loving and devoted wife working tirelessly with her husband. Her leadership radiates as she passionately directs the Women’s Ministry.</p>
          <p>Her desire is to see women grow and live out their God ordained purpose, because only then will they find true contentment. Under her direction, women meet on second Tuesdays for interactive Bible study, fellowship, and prayer. She is also mindful to reach back and touch the next generation.</p>
          <p>To invite First Lady Wooden, contact Evangelist Patricia Lester at (919) 829 6184.</p>
          <a class="btn btn-ink" href="womens-ministry.html">Women’s Ministry</a>
        </div>
        <div class="frame">
          <img src="assets/images/womens.jpg" alt="Women's ministry at Upper Room" width="1200" height="800">
        </div>
      </div>
    </section>
''',
)

pages["statement-of-faith.html"] = page(
    "Statement of Faith | Upper Room COGIC",
    "What Upper Room Church of God in Christ believes about the Bible, God, salvation, and the Holy Spirit.",
    "about.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Doctrine</p>
        <h1>Statement of Faith</h1>
        <p>What we believe as a church body.</p>
      </div>
    </header>

    <section class="ink-slab">
      <div class="band">
        <ol class="creed reveal">
          <li><span class="n">01</span><div><h3>The Bible</h3><p>We believe the Bible to be the inspired and only infallible written Word of God.</p></div></li>
          <li><span class="n">02</span><div><h3>God</h3><p>We believe that there is one God eternally existent in three persons: God the Father, God the Son, and God the Holy Spirit.</p></div></li>
          <li><span class="n">03</span><div><h3>The Church</h3><p>We believe in the Blessed Hope, which is the rapture of the Church of God, which is in Christ, at His return.</p></div></li>
          <li><span class="n">04</span><div><h3>Sin</h3><p>We believe that the only means of being cleansed from sin is through repentance and faith in the precious Blood of Jesus Christ.</p></div></li>
          <li><span class="n">05</span><div><h3>Salvation</h3><p>We believe that regeneration by the Holy Ghost is absolutely essential for personal salvation.</p></div></li>
          <li><span class="n">06</span><div><h3>Christ</h3><p>We believe that the redemptive work of Christ on the Cross provides healing for the human body in answer to believing prayer.</p></div></li>
          <li><span class="n">07</span><div><h3>The Holy Ghost</h3><p>We believe that the Baptism in the Holy Spirit, according to Acts 2:4, is given to believers who ask for it.</p></div></li>
          <li><span class="n">08</span><div><h3>Sanctification</h3><p>We believe in the sanctifying power of the Holy Spirit, by whose indwelling the Christian is enabled to live a holy and separated life in this present world.</p></div></li>
        </ol>
        <p class="reveal" style="margin-top:1.5rem;color:var(--gold);font-family:var(--font-display);font-size:1.4rem;">Amen.</p>
      </div>
    </section>
''',
)

pages["mens-ministry.html"] = page(
    "Men’s Ministry | Upper Room COGIC",
    "Men's Ministry at Upper Room COGIC: prayer, Bible study, shelter service, and community outreach.",
    "ministries.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Connect</p>
        <h1>Men’s Ministry</h1>
        <p>A community of mighty men who love God, family, and ministry.</p>
      </div>
    </header>

    <section class="band">
      <div class="offset reveal">
        <div class="frame">
          <img src="assets/images/mens.jpg" alt="Men of Upper Room" width="1200" height="800">
        </div>
        <div class="copy">
          <p class="kicker">What we believe</p>
          <h2>Jesus is Lord, and men should stand like it</h2>
          <p>God’s Word should be preached without hesitation. Our senior statesmen have sage wisdom to share. Men should be men: strength under the Lordship of Christ is welcome here.</p>
        </div>
      </div>
    </section>

    <section class="schedule-block reveal">
      <h2>Monthly schedule</h2>
      <table class="schedule-table">
        <thead><tr><th>When</th><th>Event</th><th>Details</th></tr></thead>
        <tbody>
          <tr><td>2nd Saturday</td><td>Community food service</td><td>8:30 to 11:00 a.m.</td></tr>
          <tr><td>2nd Saturday</td><td>Men’s shelter service</td><td>5:30 to 7:30 p.m.</td></tr>
          <tr><td>Every Tuesday</td><td>Men’s Prayer</td><td>6:00 to 6:30 a.m. by conference call</td></tr>
          <tr><td>4th Tuesday</td><td>Men’s Bible Study</td><td>7:30 to 8:30 p.m. with Bishop Wooden</td></tr>
        </tbody>
      </table>
    </section>

    <ul class="detail-list">
      <li class="reveal"><h3>Man Down</h3><p>Shelter and food bank service that puts faith into action for neighbors in need.</p></li>
      <li class="reveal"><h3>Men’s In Reach and Out Reach</h3><p>Care for brothers inside the house and outreach beyond our walls.</p></li>
      <li class="reveal"><h3>Sick and Shut in Ministry</h3><p>Presence and prayer for those who cannot gather with us in person.</p></li>
      <li class="reveal"><h3>Veterans Commission and Life Skills</h3><p>Support for veterans and practical growth for men building strong homes.</p></li>
    </ul>
''',
)

pages["womens-ministry.html"] = page(
    "Women’s Ministry | Upper Room COGIC",
    "Women's Ministry at Upper Room COGIC led by First Lady Pamela Wooden, including 2nd Tuesday Night Sisters.",
    "ministries.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Connect</p>
        <h1>Women’s Ministry</h1>
        <p>Discipleship, mentorship, and fellowship for women of all ages.</p>
      </div>
    </header>

    <section class="band">
      <div class="offset flip reveal">
        <div class="copy">
          <p class="kicker">2nd Tuesday Night Sisters</p>
          <h2>Interactive Bible study, fellowship, and prayer</h2>
          <p>Women meet monthly from March to October for an interactive and socially engaging Bible study. The focus is intensifying prayer life and walking in God ordained purpose under the leadership of First Lady Pamela Wooden.</p>
          <p>Gatherings are at 7:00 p.m. on second Tuesdays.</p>
          <a class="btn btn-ink" href="meet-first-lady.html">Meet First Lady Wooden</a>
        </div>
        <div class="frame">
          <img src="assets/images/womens.jpg" alt="Women's ministry gathering" width="1200" height="800">
        </div>
      </div>
    </section>

    <ul class="detail-list">
      <li class="reveal"><h3>Fit 4 Praise</h3><p>Health and praise woven together for spirit, soul, and body.</p></li>
      <li class="reveal"><h3>Hospitality Committee</h3><p>Warm welcome and care for guests and members throughout the house.</p></li>
      <li class="reveal"><h3>In Reach Ministry</h3><p>Sisterhood that checks in, encourages, and supports women through every season.</p></li>
      <li class="reveal"><h3>Intercessory Prayer Team</h3><p>Women standing in the gap for the church, families, and the city.</p></li>
      <li class="reveal"><h3>Married Couples, Ministers’ Wives, Missionary Circle, Mother’s Board</h3><p>Specialized circles that strengthen marriage, ministry households, missions, and maternal wisdom.</p></li>
      <li class="reveal"><h3>Music and Fine Arts Committee</h3><p>Creative gifts offered for the worship of God.</p></li>
    </ul>
''',
)

pages["youth-ministry.html"] = page(
    "Youth Ministry | Upper Room COGIC",
    "Generation NOW youth ministry at Upper Room COGIC for children, teens, and young adults.",
    "ministries.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Generation NOW</p>
        <h1>Youth Ministry</h1>
        <p>Equipping young men and women to become God’s representatives on earth.</p>
      </div>
    </header>

    <section class="band">
      <div class="offset reveal">
        <div class="frame">
          <img src="assets/images/youth.jpg" alt="Youth at Upper Room" width="1200" height="800">
        </div>
        <div class="copy">
          <p class="kicker">Mission</p>
          <h2>Stand on God’s truth in any situation</h2>
          <p>Generation NOW is Upper Room’s ministry for young people. Through teaching, fellowship, and evangelism, students become critical thinkers and wise decision makers who live God First.</p>
          <p>Thursday Night Teaching meets at 7:30 p.m. for teens up to age 18.</p>
          <a class="btn btn-ink" href="events.html">See IMPACT events</a>
        </div>
      </div>
    </section>

    <ul class="detail-list">
      <li class="reveal"><h3>Children’s Church</h3><p>Ages 4 through 11 during the 8:00 a.m. service, synced with the God First message.</p></li>
      <li class="reveal"><h3>Male Academy</h3><p>Boys ages 8 through 12 learn foundational principles and social skills.</p></li>
      <li class="reveal"><h3>Men of Valor</h3><p>Young men ages 13 and up learn to stand on God’s Word as Kingdom leaders.</p></li>
      <li class="reveal"><h3>Girls of Destiny</h3><p>Girls 12 and under celebrating God given abilities together.</p></li>
      <li class="reveal"><h3>Ladies of the King’s Court</h3><p>Young ladies ages 13 and up learning to live holy, sanctified lives.</p></li>
      <li class="reveal"><h3>Youth Evangelism</h3><p>Young believers sharing Christ wherever they go.</p></li>
    </ul>
''',
)

pages["evangelism.html"] = page(
    "Evangelism | Upper Room COGIC",
    "Evangelism ministries at Upper Room COGIC including outreach, food bank, prison ministry, and Happy Warriors.",
    "ministries.html",
    '''    <header class="sub-open">
      <div class="inner">
        <p class="kicker">Connect</p>
        <h1>Evangelism</h1>
        <p>Showing the love and mercy of Christ to Raleigh and our regional community.</p>
      </div>
    </header>

    <section class="band">
      <div class="offset reveal">
        <div class="frame">
          <img src="assets/images/evangelism.jpg" alt="Evangelism outreach" width="1200" height="800">
        </div>
        <div class="copy">
          <p class="kicker">The Great Commission</p>
          <h2>Reach the lost. Help the hurting.</h2>
          <p>We have a burning passion to reach the lost with the message of Jesus Christ and to help those who are in need. This ministry meets on the third Saturdays of each month to canvass the community with the gospel.</p>
          <a class="btn btn-ink" href="events.html">Outreach calendar</a>
        </div>
      </div>
    </section>

    <ul class="detail-list">
      <li class="reveal"><h3>Prison Ministry</h3><p>Bible study at correctional centers throughout North Carolina, South Carolina, and Virginia.</p></li>
      <li class="reveal"><h3>Food Bank</h3><p>Wholesome food for families on the second Saturday of each month from 10:00 a.m. to 12:00 p.m.</p></li>
      <li class="reveal"><h3>Home and Foreign Mission</h3><p>Support for ministries near and far, and care for church members facing financial difficulty.</p></li>
      <li class="reveal"><h3>Happy Warriors</h3><p>Inspired by Proverbs 31:8, sharing the gospel and practical help for women who are afraid and discouraged.</p></li>
    </ul>
''',
)

for name, content in pages.items():
    (ROOT / name).write_text(content)
    print("wrote", name)

# Sync nav + footer on existing pages
import re

EXISTING = [
    "index.html",
    "about.html",
    "visit.html",
    "watch.html",
    "ministries.html",
    "give.html",
]

def replace_nav_block(html: str, active: str) -> str:
    new_nav = f'''      <nav class="site-nav" aria-label="Primary">
{nav(active)}
      </nav>'''
    return re.sub(
        r'<nav class="site-nav" aria-label="Primary">[\s\S]*?</nav>',
        new_nav,
        html,
        count=1,
    )

def replace_footer(html: str) -> str:
    return re.sub(
        r'<footer class="site-footer">[\s\S]*?</footer>',
        FOOTER,
        html,
        count=1,
    )

for name in EXISTING:
    path = ROOT / name
    text = path.read_text()
    text = replace_nav_block(text, name)
    text = replace_footer(text)
    # Ensure solid header stays as designed on home (home uses non-solid)
    path.write_text(text)
    print("updated", name)

# Enrich ministries and about with links to new pages
ministries = (ROOT / "ministries.html").read_text()
if "mens-ministry.html" not in ministries:
    ministries = ministries.replace(
        '<p>Ask an usher on Sunday, or call the church office at (919) 829 6160.</p>',
        '<p>Ask an usher on Sunday, or call the church office at (919) 829 6160. Explore <a class="text-link" href="mens-ministry.html">Men</a>, <a class="text-link" href="womens-ministry.html">Women</a>, <a class="text-link" href="youth-ministry.html">Youth</a>, and <a class="text-link" href="evangelism.html">Evangelism</a>.</p>',
    )
    (ROOT / "ministries.html").write_text(ministries)

about = (ROOT / "about.html").read_text()
if "meet-bishop.html" not in about:
    about = about.replace(
        '<p>Whether you join us on Idlewood Village Drive or online through the God First Official Channel, you will hear one refrain: put God first.</p>',
        '<p>Whether you join us on Idlewood Village Drive or online through the God First Official Channel, you will hear one refrain: put God first.</p>\n        <p><a class="text-link" href="meet-bishop.html">Meet Bishop Wooden</a> · <a class="text-link" href="meet-first-lady.html">Meet First Lady Wooden</a> · <a class="text-link" href="statement-of-faith.html">Statement of Faith</a> · <a class="text-link" href="contact.html">Contact</a></p>',
    )
    (ROOT / "about.html").write_text(about)

print("done", len(list(ROOT.glob('*.html'))), "html files")
