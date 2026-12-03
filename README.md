# 🐸 🐍 ⚙️

"The Amazon Scraper" is a cool web scraper built with Selenium that collects product titles and prices from Amazon and turns them into spreadsheets. Users can choose between saving their results as .csv or .xlsx files, making it easier to review products and find interesting deals. :)

# ⚙️ Installation
### Prerequisites
* Python 3.12.3
* Git
* pip (pip3 in linux)
* Libraries in 'requirements.txt'

**Installation steps**
1. Clone the repository:
 ```bash
git clone https://github.com/pythonbyfrogs/The-Amazon-Scraper
cd "The Amazon Scraper"
```
2. Install dependencies:
```bash
py -m pip install -r requirements.txt
```
- Linux and Mac OS:
```bash
python3 -m pip install -r requirements.txt
```
3. Running the scraper:
```bash
py main.py
```
- Linux and Mac OS:
```bash
python3 main.py
```

# 👀 Tech stack
### Structure
The scraping module is located in the `Scraping` folder. The `Config` folder stores browser settings in a `.json` file, while all scraped data is saved in the `Dataframes` folder.
Here is the complete project structure:
#
![Example of the Structure](assets/previewStructure.png)
#


### Ads availability
The availability and reliability of the ads are not guaranteed by the Scraper, it only takes the ads from Amazon's website and saves it into spreadsheets. Check the products in the original website.


### Sites
The monitored sites are:
* https://www.amazon.com.br/
* https://www.amazon.com/

### Working
![Example of the generated spreadsheet](assets/previewScraper.png)
**Program flow:**
```bash
[1] Start # Start Scraping
[2] Switch Browser # Change web browser
[3] Exit # Exits... I think
```
**If [1]:**
- Ask for the desired Amazon marketplace.
- (Scraps it)
- Ask for the desired spreadsheet format.

**If [2]:**
- Ask your web browser
- Puts it into Config/settings.json
### Drink more water. 🥤
![Example of the generated spreadsheet](assets/previewCode.png)