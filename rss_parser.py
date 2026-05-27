import feedparser
from datetime import datetime
from models import db, Category, Article
from time import mktime

RSS_FEEDS = {
    'Sport': 'https://www.gsp.ro/rss.xml',
    'Tech': 'https://www.go4it.ro/rss',
    'Stiri': 'https://www.digi24.ro/rss',
}

def fetch_and_save_articles(app):
    with app.app_context():
        for cat_name, url in RSS_FEEDS.items():
            category = Category.query.filter_by(name=cat_name).first()
            if not category:
                category = Category(name=cat_name)
                db.session.add(category)
                db.session.commit()
            
            feed = feedparser.parse(url)
            for entry in feed.entries:
                if not Article.query.filter_by(link=entry.link).first():
                    pub_date = datetime.utcnow()
                    if hasattr(entry, 'published_parsed') and entry.published_parsed:
                        pub_date = datetime.fromtimestamp(mktime(entry.published_parsed))
                    
                    content = ""
                    if hasattr(entry, 'summary'):
                        content = entry.summary
                        
                    article = Article(
                        title=entry.title,
                        link=entry.link,
                        content=content,
                        pub_date=pub_date,
                        category_id=category.id
                    )
                    db.session.add(article)
            db.session.commit()
