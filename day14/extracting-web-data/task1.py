from bs4 import BeautifulSoup
html_menu = """
<ul class="nav-links">
    <li><a href="Navi chali nr railway police line,Anand">Home</a></li>
    <li><a href="I'm a Python learner from Anand, Gujarat. 
I'm currently learning Web Scraping, APIs and BeautifulSoup. 
I love to learn by building small projects and solving real tasks.">About Us</a></li>
    <li><a href="835786707">Contact</a></li>
</ul>
"""
soup = BeautifulSoup(html_menu, 'html.parser')
links = soup.find_all('a')
for link in links:
    print(link['href'])