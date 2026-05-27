from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Category, Article, SavedSearch
from rss_parser import fetch_and_save_articles
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_pentru_newshub'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///newshub.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    page = request.args.get('page', 1, type=int)
    search_query = request.args.get('q', '')
    
    query = Article.query.order_by(Article.pub_date.desc())
    
    if search_query:
        query = query.filter(Article.title.ilike(f'%{search_query}%') | Article.content.ilike(f'%{search_query}%'))
        
    articles = query.paginate(page=page, per_page=10)
    categories = Category.query.all()
    
    return render_template('index.html', articles=articles, categories=categories, search_query=search_query)

@app.route('/category/<int:category_id>')
def category_view(category_id):
    page = request.args.get('page', 1, type=int)
    category = Category.query.get_or_404(category_id)
    articles = Article.query.filter_by(category_id=category_id).order_by(Article.pub_date.desc()).paginate(page=page, per_page=10)
    categories = Category.query.all()
    return render_template('index.html', articles=articles, categories=categories, current_category=category)

@app.route('/article/<int:article_id>')
def article_view(article_id):
    article = Article.query.get_or_404(article_id)
    return render_template('article.html', article=article)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('home'))
        else:
            flash('Datele introduse sunt incorecte')
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not email or not username or not password:
            flash('Toate campurile sunt obligatorii')
            return redirect(url_for('register'))
            
        if User.query.filter_by(email=email).first():
            flash('Email-ul exista deja')
            return redirect(url_for('register'))
            
        if User.query.filter_by(username=username).first():
            flash('Username-ul exista deja')
            return redirect(url_for('register'))
            
        new_user = User(email=email, username=username, password_hash=generate_password_hash(password, method='pbkdf2:sha256'))
        db.session.add(new_user)
        db.session.commit()
        
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/favorite/<int:article_id>', methods=['POST'])
@login_required
def toggle_favorite(article_id):
    article = Article.query.get_or_404(article_id)
    if article in current_user.favorites:
        current_user.favorites.remove(article)
    else:
        current_user.favorites.append(article)
    db.session.commit()
    return redirect(url_for('article_view', article_id=article_id))

@app.route('/favorites')
@login_required
def favorites():
    return render_template('favorites.html', articles=current_user.favorites)

@app.route('/save_search', methods=['POST'])
@login_required
def save_search():
    query = request.form.get('query')
    if query:
        new_search = SavedSearch(search_term=query, user_id=current_user.id)
        db.session.add(new_search)
        db.session.commit()
    return redirect(url_for('saved_searches'))

@app.route('/saved_searches')
@login_required
def saved_searches():
    searches = SavedSearch.query.filter_by(user_id=current_user.id).all()
    return render_template('saved_searches.html', searches=searches)

@app.route('/delete_search/<int:search_id>', methods=['POST'])
@login_required
def delete_search(search_id):
    search = SavedSearch.query.get_or_404(search_id)
    if search.user_id == current_user.id:
        db.session.delete(search)
        db.session.commit()
    return redirect(url_for('saved_searches'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        fetch_and_save_articles(app)
    app.run(debug=True)
