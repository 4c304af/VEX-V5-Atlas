"""Exercise upstream Python link aliases without rebuilding the corpus."""
from bs4 import BeautifulSoup
from build_docs import repair_python_links

headings={'python/Drivetrain':{'set_position','ifelse'},
          'python/Logic/Functions':{'functions-with-parameters'},
          'python/Logic/Events':{'create-an-event','register-functions-to-an-event'},
          'python/3-wire/light-sensor':{'light'}}

def repaired(reference,document='python/Drivetrain'):
    soup=BeautifulSoup('<a></a>','html.parser');soup.a['href']=reference
    repair_python_links(soup,document,headings)
    return soup.a['href']

assert repaired('#set-position')=='#set_position'
assert repaired('#if-else')=='#ifelse'
assert repaired('#light-1','python/3-wire/light-sensor')=='#light'
assert repaired('#class-constructors','python/Logic/Events')=='#create-an-event'
assert repaired('#doc/python/Logic/Events#using-events-with-parameters')=='#doc/python/Logic/Events#register-functions-to-an-event'
for reference in ['/home/python/Logic/Functions.html',
                  'https://api.vex.com/v5/home/python/Logic/Functions.html',
                  'https://api.vex.com/v5/home/cpp//home/python/Logic/Functions.html']:
    assert repaired(reference)=='#doc/python/Logic/Functions',reference
assert repaired('/home/python/Logic/Functions.html#functions-with-parameters')=='#doc/python/Logic/Functions#functions-with-parameters'
assert repaired('https://other.example/home/python/Logic/Functions.html')=='https://other.example/home/python/Logic/Functions.html'
assert repaired('#future-method')=='#future-method'
print('PASS Python local anchors, cross-page aliases, absolute official paths and external link boundaries')
