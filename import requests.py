import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import csv
import time
import re
from urllib.parse import urljoin, urlparse

# List of company career pages
COMPANIES = [
    {"name": "LANXESS", "url": "https://lanxess.com/en/Company/Careers"},
    {"name": "BASF", "url": "https://www.basf.com/ca/en/careers.html"},
    {"name": "Evonik", "url": "https://careers.evonik.com/en"},
    {"name": "Dow", "url": "https://www.dow.com/en-us/careers.html"},
    {"name": "Solvay", "url": "https://www.solvay.com/en/careers"},
    {"name": "Clariant", "url": "https://www.clariant.com/en/careers"},
    {"name": "Ashland", "url": "https://www.ashland.com/careers"},
    {"name": "Huntsman", "url": "https://www.huntsman.com/careers"},
    {"name": "Kemira", "url": "https://www.kemira.com/careers/"},
    {"name": "Univar Solutions", "url": "https://www.univarsolutions.com/careers/"},
    {"name": "OTI Lumionics", "url": "https://www.otilumionics.com/careers"},
    {"name": "Grafoid", "url": "https://grafoid.com/careers/"},
    {"name": "NanoXplore", "url": "https://nanoxplore.ca/en/careers/"},
    {"name": "Applied Nanotools", "url": "https://www.appnanotools.com/careers"},
    {"name": "Xanadu", "url": "https://www.xanadu.ai/careers"},
    {"name": "PPG", "url": "https://jobs.ppg.com/"},
    {"name": "Sherwin-Williams", "url": "https://www.sherwin-williams.com/careers"},
    {"name": "Axalta", "url": "https://www.axalta.com/corporate/en_US/careers.html"},
    {"name": "AkzoNobel", "url": "https://www.akzonobel.com/en/careers"},
    {"name": "Henkel", "url": "https://www.henkel.com/careers"},
    {"name": "3M", "url": "https://www.3m.com/3M/en_US/careers-us/"},
    {"name": "Sika", "url": "https://www.sika.com/en/careers.html"},
    {"name": "Parker Hannifin", "url": "https://www.parker.com/us/en/careers.html"},
    {"name": "Magna", "url": "https://www.magna.com/careers"},
    {"name": "Linamar", "url": "https://www.linamar.com/careers"},
    {"name": "Martinrea", "url": "https://www.martinrea.com/careers"},
    {"name": "Woodbridge Group", "url": "https://woodbridgegroup.com/careers/"},
    {"name": "ABC Technologies", "url": "https://abc-technologies.com/en/careers"},
    {"name": "Multimatic", "url": "https://www.multimatic.com/careers/"},
    {"name": "Burloak Technologies", "url": "https://burloaktech.com/careers/"},
    {"name": "Pratt & Whitney", "url": "https://www.prattwhitney.com/careers"},
    {"name": "Bombardier", "url": "https://bombardier.com/en/careers"},
    {"name": "MDA Space", "url": "https://mda.space/en/careers"},
    {"name": "Celestica", "url": "https://www.celestica.com/careers"},
    {"name": "Flex", "url": "https://flex.com/careers"},
    {"name": "Ciena", "url": "https://www.ciena.com/about/careers/"},
    {"name": "STMicroelectronics", "url": "https://www.st.com/content/st_com/en/about/careers.html"},
    {"name": "Teledyne", "url": "https://www.teledynecareers.com/"},
    {"name": "CMC Microsystems", "url": "https://www.cmc.ca/careers/"},
    {"name": "Apotex", "url": "https://www.apotex.com/ca/en/careers"},
    {"name": "Teva", "url": "https://www.tevapharm.com/careers/"},
    {"name": "Pfizer", "url": "https://www.pfizer.com/careers"},
    {"name": "Novartis", "url": "https://www.novartis.com/careers"},
    {"name": "Sanofi", "url": "https://www.sanofi.com/en/careers"},
    {"name": "AstraZeneca", "url": "https://careers.astrazeneca.com/"},
    {"name": "Amgen", "url": "https://www.amgen.com/careers/"},
    {"name": "Thermo Fisher Scientific", "url": "https://jobs.thermofisher.com/"},
    {"name": "Jubilant HollisterStier", "url": "https://www.jubilanthollister.com/careers"},
    {"name": "Pharmascience", "url": "https://www.pharmascience.com/en/careers/"},
    {"name": "Novachem", "url": "https://www.novachem.com/careers/"},
    {"name": "INEOS Styrolution", "url": "https://www.ineos-styrolution.com/Careers"},
    {"name": "SABIC", "url": "https://www.sabic.com/en/careers"},
    {"name": "Trinseo", "url": "https://www.trinseo.com/Careers"},
    {"name": "Covestro", "url": "https://www.covestro.com/en/careers"},
    {"name": "DuPont", "url": "https://www.dupont.com/careers.html"},
    {"name": "Avient", "url": "https://www.avient.com/careers"},
    {"name": "LyondellBasell", "url": "https://www.lyondellbasell.com/en/careers/"},
    {"name": "Ravago", "url": "https://www.ravago.com/en/careers"},
    {"name": "PlastiComp", "url": "https://www.plasticomp.com/about-us/careers/"},
    {"name": "ArcelorMittal", "url": "https://canada.arcelormittal.com/careers"},
    {"name": "Stelco", "url": "https://www.stelco.com/careers"},
    {"name": "Tenaris", "url": "https://www.tenaris.com/en/careers/"},
    {"name": "Linde", "url": "https://www.linde.com/careers"},
    {"name": "Air Liquide", "url": "https://www.airliquide.com/canada/careers"},
    {"name": "Hatch", "url": "https://www.hatch.com/Careers"},
    {"name": "Gerdau", "url": "https://www2.gerdau.com/careers"},
    {"name": "Samuel", "url": "https://www.samuel.com/careers"},
    {"name": "Rio Tinto", "url": "https://www.riotinto.com/careers"},
    {"name": "Glencore", "url": "https://www.glencore.com/careers"},
    {"name": "General Motors", "url": "https://search-careers.gm.com/en/"},
    {"name": "Ford", "url": "https://corporate.ford.com/careers.html"},
    {"name": "Electrovaya", "url": "https://www.electrovaya.com/careers/"},
    {"name": "Li-Cycle", "url": "https://li-cycle.com/careers/"},
    {"name": "Nano One", "url": "https://nanoone.ca/company/careers/"},
    {"name": "EnerSys", "url": "https://www.enersys.com/en/about-enersys/careers/"},
    {"name": "SGS", "url": "https://www.sgs.com/en-ca/careers"},
    {"name": "Bureau Veritas", "url": "https://group.bureauveritas.com/careers"},
    {"name": "Intertek", "url": "https://www.intertek.com/careers/"},
    {"name": "TÜV Rheinland", "url": "https://www.tuv.com/canada/en/career.html"},
    {"name": "Element Materials Technology", "url": "https://www.element.com/careers"},
    {"name": "ALS", "url": "https://www.alsglobal.com/careers"},
    {"name": "Maxxam Analytics", "url": "https://www.maxxam.ca/careers"},
    {"name": "Bodycote", "url": "https://www.bodycote.com/careers/"},
    {"name": "Natural Resources Canada", "url": "https://www.canada.ca/en/natural-resources-canada/careers.html"},
    {"name": "Inertia Engineering", "url": "https://www.inertia.ca/careers/"},
    {"name": "Design 1st", "url": "https://www.design1st.com/careers"},
    {"name": "Insight Product Development", "url": "https://www.insightpd.com/careers/"},
    {"name": "Bayview Innovation Group", "url": "https://www.bayviewig.com/careers"},
    {"name": "Creaform", "url": "https://www.creaform3d.com/en/careers"},
    {"name": "SNC-Lavalin", "url": "https://www.snclavalin.com/en/careers"},
    {"name": "WSP", "url": "https://www.wsp.com/en-ca/careers"},
    {"name": "AECOM", "url": "https://aecom.com/careers/"},
    {"name": "Stantec", "url": "https://www.stantec.com/en/careers"},
    {"name": "Jacobs", "url": "https://www.jacobs.com/careers"},
    {"name": "Nokia", "url": "https://www.nokia.com/about-us/careers/"},
    {"name": "Ericsson", "url": "https://www.ericsson.com/en/careers"},
    {"name": "BlackBerry", "url": "https://www.blackberry.com/us/en/company/careers"},
    {"name": "March Networks", "url": "https://www.marchnetworks.com/company/careers/"},
    {"name": "Wesley Clover", "url": "https://wesleyclover.com/careers/"},
    {"name": "Mitel", "url": "https://www.mitel.com/careers"},
    {"name": "Ross Video", "url": "https://www.rossvideo.com/company/careers/"},
    {"name": "National Research Council", "url": "https://nrc.canada.ca/en/careers"},
    {"name": "General Dynamics Land Systems", "url": "https://gdls.com/careers/"},
    {"name": "Lockheed Martin", "url": "https://www.lockheedmartin.com/en-us/careers.html"},
    {"name": "CAE", "url": "https://www.cae.com/careers/"},
    {"name": "L3Harris", "url": "https://www.l3harris.com/careers"},
    {"name": "McMaster University", "url": "https://www.workingatmcmaster.ca/"},
    {"name": "Valbruna Slater", "url": "https://www.valbrunaslater.com/careers/"},
    {"name": "Mohawk College", "url": "https://www.mohawkcollege.ca/about-mohawk/careers"},
    {"name": "Guardian Glass", "url": "https://guardian.com/careers"},
    {"name": "Silfab Solar", "url": "https://silfabsolar.com/careers/"},
    {"name": "University of Waterloo", "url": "https://uwaterloo.ca/hire/"},
    {"name": "OpenText", "url": "https://www.opentext.com/about/careers"},
    {"name": "D2L", "url": "https://www.d2l.com/careers/"},
    {"name": "Clearpath Robotics", "url": "https://clearpathrobotics.com/careers/"},
    {"name": "Christie Digital", "url": "https://www.christiedigital.com/about-christie/careers/"},
    {"name": "Honeywell", "url": "https://www.honeywell.com/us/en/careers"},
    {"name": "Toyota", "url": "https://www.toyota.ca/toyota/en/about/careers"},
    {"name": "Loblaw", "url": "https://www.loblaw.ca/en/careers"},
    {"name": "ATS Automation", "url": "https://atsautomation.com/careers/"},
    {"name": "Conestoga College", "url": "https://www.conestogac.on.ca/careers"},
    {"name": "Erwin Hymer Group", "url": "https://www.erwinhymergroup.com/career.html"},
    {"name": "Sandvik Coromant", "url": "https://www.sandvik.coromant.com/careers"},
    {"name": "Brose", "url": "https://www.brose.com/en/careers/"},
    {"name": "Apel Technologies", "url": "https://www.apeltech.com/careers/"},
    {"name": "London Health Sciences Centre", "url": "https://www.lhsc.on.ca/careers"},
    {"name": "Fanshawe College", "url": "https://www.fanshawec.ca/about-fanshawe/careers"},
    {"name": "InfoTech", "url": "https://www.infotech.com/careers"},
    {"name": "Trojan Technologies", "url": "https://www.trojanuv.com/about-us/careers/"},
    {"name": "EllisDon", "url": "https://www.ellisdon.com/careers"},
    {"name": "Maple Leaf Foods", "url": "https://www.mapleleaffoods.com/careers/"},
    {"name": "Albireo Energy", "url": "https://www.albireo.com/careers"},
    {"name": "Sifton Properties", "url": "https://sifton.com/careers/"},
    {"name": "Arclin", "url": "https://www.arclin.com/careers"},
    {"name": "Stellantis", "url": "https://www.stellantis.com/en/careers"},
    {"name": "Nemak", "url": "https://www.nemak.com/careers"},
    {"name": "FORVIA", "url": "https://www.forvia.com/en/careers"},
    {"name": "Valiant TMS", "url": "https://www.valianttms.com/careers"},
    {"name": "Minth Group", "url": "https://www.minthgroup.com/career/"},
    {"name": "IGB Automotive", "url": "https://www.igbautomotive.com/careers"},
    {"name": "Windsor Mold", "url": "https://www.windsormold.com/careers/"},
    {"name": "Hirotec", "url": "https://www.hirotec.co.jp/en/careers"},
    {"name": "University of Windsor", "url": "https://www.uwindsor.ca/hr/"},
    {"name": "Imperial Oil", "url": "https://www.imperialoil.ca/en-CA/company/careers"},
    {"name": "Shell", "url": "https://www.shell.ca/en_ca/careers.html"},
    {"name": "Suncor", "url": "https://www.suncor.com/en-ca/careers"},
    {"name": "ARLANXEO", "url": "https://www.arlanxeo.com/en/about-us/careers/"},
    {"name": "Cabot Corporation", "url": "https://www.cabotcorp.com/careers"},
    {"name": "CF Industries", "url": "https://www.cfindustries.com/careers"},
    {"name": "Plains Midstream", "url": "https://www.plains.com/careers/"},
    {"name": "Air Products", "url": "https://www.airproducts.com/company/careers"},
    {"name": "Diamond Petrochemicals", "url": "https://www.diamondpetrochemicals.com/careers"},
    {"name": "TransAlta", "url": "https://www.transalta.com/careers/"},
    {"name": "Enbridge", "url": "https://www.enbridge.com/careers"},
    {"name": "Lambton College", "url": "https://www.lambtoncollege.ca/About_Us/Employment_Opportunities/"},
    {"name": "INVISTA", "url": "https://www.invista.com/en/careers.html"},
    {"name": "Novelis", "url": "https://www.novelis.com/careers/"},
    {"name": "Queen's University", "url": "https://www.queensu.ca/humanresources/"},
    {"name": "St. Lawrence College", "url": "https://www.stlawrencecollege.ca/about/employment"},
    {"name": "Kingston Health Sciences Centre", "url": "https://www.kingstonhsc.ca/careers"},
    {"name": "GreenCentre Canada", "url": "https://greencentrecanada.com/careers/"},
    {"name": "Xylem", "url": "https://www.xylem.com/en-us/careers/"},
    {"name": "GE", "url": "https://www.ge.com/careers"},
    {"name": "Siemens", "url": "https://www.siemens.com/ca/en/company/jobs.html"},
    {"name": "Trent University", "url": "https://www.trentu.ca/hr/"},
    {"name": "Fleming College", "url": "https://flemingcollege.ca/about-fleming/careers"},
    {"name": "PepsiCo", "url": "https://www.pepsicojobs.com/"},
    {"name": "Peterborough Utilities", "url": "https://www.peterboroughutilities.ca/Careers"},
    {"name": "Ontario Power Generation", "url": "https://www.opg.com/careers/"},
    {"name": "Ontario Tech University", "url": "https://ontariotechu.ca/careers/"},
    {"name": "Durham College", "url": "https://durhamcollege.ca/about/work-at-dc"},
    {"name": "Lakeridge Health", "url": "https://www.lakeridgehealth.on.ca/en/careers/"},
    {"name": "Aecon", "url": "https://aecon.com/careers"},
    {"name": "Teknion", "url": "https://www.teknion.com/careers"},
    {"name": "Oshawa PUC", "url": "https://opuc.on.ca/careers/"},
    {"name": "SouthMedic", "url": "https://www.southmedic.com/careers/"},
    {"name": "AMD", "url": "https://www.amd.com/en/corporate/careers.html"},
    {"name": "IBM", "url": "https://www.ibm.com/ca-en/employment/"},
    {"name": "Aviva", "url": "https://www.aviva.ca/en/about-us/careers/"},
    {"name": "Huawei", "url": "https://www.huawei.com/ca/careers"},
    {"name": "Hyundai", "url": "https://www.hyundai.com/ca/en/about-us/careers"},
    {"name": "Corning", "url": "https://www.corning.com/worldwide/en/careers.html"},
    {"name": "Honda Manufacturing", "url": "https://www.honda.ca/honda_canada_manufacturing"},
    {"name": "Ferrero", "url": "https://www.ferrero.com/ca/en/careers"},
    {"name": "UPS", "url": "https://www.jobs-ups.com/"},
    {"name": "Spin Master", "url": "https://www.spinmaster.com/en-CA/careers"},
    {"name": "Johnson Controls", "url": "https://www.johnsoncontrols.com/careers"},
    {"name": "ABB", "url": "https://global.abb/group/en/careers"},
    {"name": "Nestlé", "url": "https://www.nestle.ca/en/jobs"},
    {"name": "Cargill", "url": "https://www.cargill.com/careers"},
    {"name": "Coca-Cola", "url": "https://www.coca-colacompany.com/careers"},
    {"name": "Unilever", "url": "https://www.unilever.com/careers/"},
    {"name": "Emco", "url": "https://www.emcoltd.com/careers"},
    {"name": "Williams-Sonoma", "url": "https://www.williams-sonomainc.com/careers/"},
    {"name": "Amazon Toronto", "url": "https://www.amazon.jobs/en/locations/toronto-canada"},
    {"name": "Purolator", "url": "https://www.purolator.com/en/careers"},
    {"name": "Panasonic", "url": "https://www.panasonic.com/ca/en/careers.html"},
    {"name": "Samsung", "url": "https://www.samsung.com/ca/about-us/careers/"},
    {"name": "LG", "url": "https://www.lg.com/ca_en/about-lg/careers"},
    {"name": "Canon", "url": "https://www.canon.ca/en/About-Us/Careers"},
    {"name": "Sony", "url": "https://www.sony.ca/en/careers"},
    {"name": "Xerox", "url": "https://www.xerox.com/en-ca/jobs"},
    {"name": "Ricoh", "url": "https://www.ricoh.ca/en/about-us/careers"},
    {"name": "Konica Minolta", "url": "https://www.konicaminolta.ca/en-ca/about-us/careers"},
    {"name": "Dell", "url": "https://jobs.dell.com/"},
    {"name": "Lenovo", "url": "https://jobs.lenovo.com/en_US/"},
    {"name": "HP", "url": "https://jobs.hp.com/"},
    {"name": "Epson", "url": "https://epson.ca/About-Epson/Company-Information/Careers/c/cc801"},
    {"name": "GSK", "url": "https://ca.gsk.com/en-ca/careers/"},
    {"name": "Johnson & Johnson", "url": "https://www.jnj.com/careers"},
    {"name": "Abbott", "url": "https://www.abbott.com/careers.html"},
    {"name": "Baxter", "url": "https://www.baxter.com/careers"},
    {"name": "BD", "url": "https://www.bd.com/en-ca/company/careers"},
    {"name": "Medtronic", "url": "https://www.medtronic.com/ca-en/about/careers.html"},
    {"name": "Stryker", "url": "https://careers.stryker.com/"},
    {"name": "Boston Scientific", "url": "https://www.bostonscientific.com/en-US/careers.html"},
    {"name": "Edwards Lifesciences", "url": "https://www.edwards.com/careers"},
    {"name": "Zimmer Biomet", "url": "https://www.zimmerbiomet.com/en/about-us/careers.html"},
    {"name": "Siemens Energy", "url": "https://www.siemens-energy.com/global/en/careers.html"},
    {"name": "RTX", "url": "https://www.rtx.com/careers"},
    {"name": "Emerson", "url": "https://www.emerson.com/en-ca/careers"},
    {"name": "GE HealthCare", "url": "https://www.gehealthcare.com/about/careers"},
    {"name": "Philips", "url": "https://www.careers.philips.com/ca/en"},
    {"name": "Halton", "url": "https://www.haltoncompany.com/careers/"},
    {"name": "Mohawk Industries", "url": "https://www.mohawkind.com/careers/"},
    {"name": "IKEA", "url": "https://www.ikea.com/ca/en/this-is-ikea/work-with-us/"},
    {"name": "Cogeco", "url": "https://www.cogeco.com/en/careers"},
    {"name": "Rogers", "url": "https://www.rogers.com/careers"},
    {"name": "BCE", "url": "https://www.bce.ca/careers"},
    {"name": "TELUS", "url": "https://www.telus.com/en/careers"},
    {"name": "Canadian Solar", "url": "https://www.canadiansolar.com/careers/"},
    {"name": "Cummins", "url": "https://www.cummins.com/careers"},
    {"name": "Ballard Power Systems", "url": "https://www.ballard.com/about-ballard/careers"},
    {"name": "Brock University", "url": "https://brocku.ca/human-resources/job-postings/"},
    {"name": "Niagara College", "url": "https://www.niagaracollege.ca/careers/"},
    {"name": "Resolute Forest Products", "url": "https://www.resolutefp.com/careers/"},
    {"name": "Essentia Components", "url": "https://www.essentiacomponents.com/en-ca/about/careers"},
    {"name": "SC Johnson", "url": "https://www.scjohnson.com/en/careers"},
    {"name": "Wilfrid Laurier University", "url": "https://www.wlu.ca/about/working-at-laurier/index.html"},
    {"name": "Trillium Mutual Insurance", "url": "https://www.trilliummutual.com/Careers"},
    {"name": "Wescast", "url": "https://wescast.com/careers/"},
    {"name": "University of Guelph", "url": "https://www.uoguelph.ca/hr/"},
    {"name": "Guelph Food Technology Centre", "url": "https://www.gftc.ca/careers"},
    {"name": "Guelph Manufacturing", "url": "https://guelphmanufacturing.com/join-our-team/"},
    {"name": "Sleeman Breweries", "url": "https://www.sleeman.ca/en/careers"},
    {"name": "Rogers Sugar", "url": "https://www.rogerssugar.com/careers/"},
    {"name": "Sofina Foods", "url": "https://www.sofinafoods.com/careers/"},
    {"name": "Maple Lodge Farms", "url": "https://www.maplelodgefarms.com/careers"},
    {"name": "Burnbrae Farms", "url": "https://www.burnbraefarms.com/careers/"},
    {"name": "Georgian College", "url": "https://www.georgiancollege.ca/about-georgian/work-with-us/"},
    {"name": "Royal Victoria Hospital", "url": "https://www.rvh.on.ca/careers/"},
    {"name": "Alectra Utilities", "url": "https://alectrautilities.com/about-us/careers"},
    {"name": "Rockwell Automation", "url": "https://www.rockwellautomation.com/en-us/company/careers.html"},
    {"name": "Babcock & Wilcox", "url": "https://www.babcock.com/careers"},
    {"name": "Maplesoft", "url": "https://www.maplesoft.com/company/careers/"},
    {"name": "ApplyBoard", "url": "https://www.applyboard.com/careers"},
    {"name": "Vidyard", "url": "https://www.vidyard.com/careers/"},
    {"name": "Axonify", "url": "https://axonify.com/careers/"},
    {"name": "Miovision", "url": "https://miovision.com/careers/"},
    {"name": "Zeitspace", "url": "https://zeitspace.com/careers"},
    {"name": "Sortable", "url": "https://www.sortable.com/careers/"},
    {"name": "eSentire", "url": "https://www.esentire.com/careers"},
    {"name": "FLIR Systems", "url": "https://www.flir.com/careers/"},
    {"name": "Sandvine", "url": "https://www.sandvine.com/company/careers"},
    {"name": "Alstom", "url": "https://www.alstom.com/careers"},
    {"name": "thyssenkrupp Elevator", "url": "https://www.thyssenkrupp-elevator.com/en/careers/"},
    {"name": "Otis", "url": "https://www.otis.com/en/ca/careers"},
    {"name": "KONE", "url": "https://www.kone.com/en/careers/"},
    {"name": "Schindler", "url": "https://www.schindler.com/ca/internet/en/careers.html"},
    {"name": "Carrier", "url": "https://www.carrier.com/carrier/en/ca/careers/"},
    {"name": "Trane Technologies", "url": "https://www.tranetechnologies.com/en/index/careers.html"},
    {"name": "Lennox", "url": "https://www.lennox.com/careers"},
    {"name": "Ingersoll Rand", "url": "https://www.ingersollrand.com/en-us/careers"},
    {"name": "Atlas Copco", "url": "https://www.atlascopco.com/en-ca/careers"},
    {"name": "Graco", "url": "https://www.graco.com/us/en/about-graco/careers.html"},
    {"name": "Eaton", "url": "https://www.eaton.com/ca/en-ca/company/careers.html"},
    {"name": "Schneider Electric", "url": "https://www.se.com/ca/en/about-us/careers/"},
    {"name": "Mitsubishi Electric", "url": "https://www.mitsubishielectric.ca/en/about/careers"},
    {"name": "Omron", "url": "https://www.omron.com/global/en/careers/"},
    {"name": "Festo", "url": "https://www.festo.com/ca/en/e/about-festo/careers-id_1295/"},
    {"name": "SMC", "url": "https://www.smcworld.com/en-ca/careers/"},
    {"name": "Bosch Rexroth", "url": "https://www.boschrexroth.com/en/ca/careers/"},
    {"name": "Danfoss", "url": "https://www.danfoss.com/en/about-danfoss/careers/"},
    {"name": "Brenntag", "url": "https://www.brenntag.com/careers/"},
    {"name": "IMCD", "url": "https://www.imcdgroup.com/en/careers"},
    {"name": "Azelis", "url": "https://www.azelis.com/careers"},
    {"name": "Lubrizol", "url": "https://www.lubrizol.com/Careers"},
    {"name": "Croda", "url": "https://www.croda.com/en-gb/careers"},
    {"name": "Wacker Chemie", "url": "https://www.wacker.com/cms/en-us/career/career.jsp"},
    {"name": "Momentive", "url": "https://www.momentive.com/en-us/careers/"},
    {"name": "Elkem", "url": "https://www.elkem.com/career/"},
    {"name": "VEGA", "url": "https://www.vega.com/en-ca/careers"},
    {"name": "Nouryon", "url": "https://www.nouryon.com/careers/"},
    {"name": "Archroma", "url": "https://www.archroma.com/careers"},
    {"name": "Albemarle", "url": "https://www.albemarle.com/careers"},
    {"name": "Chemours", "url": "https://www.chemours.com/en/careers"},
    {"name": "Imerys", "url": "https://www.imerys.com/careers"},
    {"name": "Elementis", "url": "https://www.elementis.com/en/careers"},
    {"name": "Plastifab", "url": "https://www.plastifab.com/company/careers/"},
    {"name": "Berry Global", "url": "https://www.berryglobal.com/careers"},
    {"name": "Pactiv Evergreen", "url": "https://www.pactivevergreen.com/Careers"},
    {"name": "Inline Plastics", "url": "https://www.inlineplastics.com/careers/"},
    {"name": "Pregis", "url": "https://www.pregis.com/about-us/careers"},
    {"name": "Sealed Air", "url": "https://www.sealedair.com/careers"},
    {"name": "Sonoco", "url": "https://www.sonoco.com/careers"},
    {"name": "Greif", "url": "https://www.greif.com/careers/"},
    {"name": "Mauser Packaging", "url": "https://www.mauserpackaging.com/careers"},
    {"name": "Winpak", "url": "https://www.winpak.com/careers/"},
    {"name": "Sigma Plastics", "url": "https://www.sigmaplasticsgroup.com/careers/"},
    {"name": "Bausch Health", "url": "https://www.bauschhealth.com/careers"},
    {"name": "Bayer", "url": "https://www.bayer.com/en/ca/canada-home"},
    {"name": "Merck", "url": "https://www.merck.ca/en/careers/"},
    {"name": "Eli Lilly", "url": "https://www.lilly.ca/en/careers/"},
    {"name": "Bristol Myers Squibb", "url": "https://www.bms.com/ca/careers.html"},
    {"name": "Gilead Sciences", "url": "https://www.gilead.com/careers"},
    {"name": "Biogen", "url": "https://www.biogen.com/en_us/careers.html"},
    {"name": "Roche", "url": "https://www.roche.ca/en/careers.html"},
    {"name": "Boehringer Ingelheim", "url": "https://www.boehringer-ingelheim.ca/en/careers"},
    {"name": "Takeda", "url": "https://www.takeda.com/en-ca/careers/"},
    {"name": "Vertex Pharmaceuticals", "url": "https://www.vrtx.com/careers/"},
    {"name": "AbbVie", "url": "https://www.abbvie.ca/careers.html"},
    {"name": "UCB", "url": "https://www.ucb.com/our-company/careers"},
    {"name": "Lundbeck", "url": "https://www.lundbeck.com/ca/careers"},
    {"name": "Sandoz", "url": "https://www.sandoz.ca/en/careers"},
    {"name": "Viatris", "url": "https://www.viatris.com/en/careers"},
    {"name": "Paracelsus Labs", "url": "https://paracellabs.com/careers/"},
    {"name": "Biovectra", "url": "https://www.biovectra.com/careers/"},
    {"name": "NSF International", "url": "https://www.nsf.org/careers"},
    {"name": "Charles River Laboratories", "url": "https://www.criver.com/about-us/careers"},
    {"name": "Labcorp", "url": "https://careers.labcorp.com/"},
    {"name": "ICON", "url": "https://careers.iconplc.com/"},
    {"name": "tesa", "url": "https://www.tesa.com/en/career"},
    {"name": "Avery Dennison", "url": "https://www.averydennison.com/en/home/careers.html"},
    {"name": "Shurtape", "url": "https://www.shurtape.com/careers"},
    {"name": "Saint-Gobain", "url": "https://www.saint-gobain.com/en/careers"},
    {"name": "Kennametal", "url": "https://www.kennametal.com/us/en/careers.html"},
    {"name": "Seco Tools", "url": "https://www.secotools.com/careers/"},
    {"name": "Iscar", "url": "https://www.iscar.com/Careers.aspx"},
    {"name": "Walter Tools", "url": "https://www.walter-tools.com/en-ca/company/career/pages/default.aspx"},
    {"name": "MW Industries", "url": "https://www.mwindustries.com/careers/"},
    {"name": "Barnes Group", "url": "https://www.barnesgroupinc.com/careers"},
    {"name": "Lee Spring", "url": "https://www.leespring.com/careers"},
    {"name": "Garlock", "url": "https://www.garlock.com/en/about/careers"},
    {"name": "Klinger", "url": "https://www.klingerindustrialgasket.com/careers/"},
    {"name": "Flexitallic", "url": "https://www.flexitallic.com/careers/"},
    {"name": "Hydro One", "url": "https://www.hydroone.com/careers"},
    {"name": "Toronto Hydro", "url": "https://www.torontohydro.com/careers"},
    {"name": "ERCO Worldwide", "url": "https://www.ercoworldwide.com/careers"},
    {"name": "Quadro Engineering", "url": "https://www.quadro.com/careers"},
    {"name": "OCWA", "url": "https://www.ocwa.com/careers"},
    {"name": "Mantu", "url": "https://www.mantu.com/careers"},
    {"name": "Quest Integrity", "url": "https://www.questintegrity.com/careers"},
    {"name": "Ontario Genomics", "url": "https://www.ontariogenomics.ca/careers/"},
    {"name": "Lightsource BP", "url": "https://www.lightsource.ca/careers.html"},
]

def get_page_content(url):
    """Fetch page content with error handling"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Error fetching {url}: {str(e)}")
        return None

def find_job_board_link(landing_url):
    """Try to find the actual job board URL from a landing page"""
    print(f"Searching for job board link on: {landing_url}")
    
    html = get_page_content(landing_url)
    if not html:
        return None
    
    soup = BeautifulSoup(html, 'html.parser')
    
    # Keywords that indicate job board links
    job_board_keywords = [
        'search jobs', 'view jobs', 'browse jobs', 'open positions',
        'job openings', 'careers portal', 'apply now', 'job opportunities',
        'find a job', 'explore jobs', 'see all jobs'
    ]
    
    # Also look for common job board platforms in URLs
    platform_domains = [
        'oraclecloud.com', 'workday.com', 'greenhouse.io', 'lever.co',
        'myworkdayjobs.com', 'taleo.net', 'icims.com', 'ultipro.com',
        'bamboohr.com', 'breezy.hr', 'jobvite.com', 'smartrecruiters.com'
    ]
    
    links = soup.find_all('a', href=True)
    
    for link in links:
        href = link.get('href', '')
        text = link.get_text(strip=True).lower()
        
        # Check if link text matches job board keywords
        if any(keyword in text for keyword in job_board_keywords):
            full_url = urljoin(landing_url, href)
            print(f"  Found potential job board: {full_url}")
            return full_url
        
        # Check if URL contains platform domain
        for domain in platform_domains:
            if domain in href.lower():
                full_url = urljoin(landing_url, href)
                print(f"  Found job board platform: {full_url}")
                return full_url
    
    print("  No job board link found")
    return None

def parse_date(date_string):
    """Try to parse various date formats"""
    if not date_string:
        return None
    
    date_string = date_string.strip().lower()
    
    # Common patterns
    patterns = [
        (r'(\d{1,2})\s+days?\s+ago', lambda m: datetime.now() - timedelta(days=int(m.group(1)))),
        (r'(\d{1,2})\s+hours?\s+ago', lambda m: datetime.now()),
        (r'yesterday', lambda m: datetime.now() - timedelta(days=1)),
        (r'today', lambda m: datetime.now()),
    ]
    
    for pattern, func in patterns:
        match = re.search(pattern, date_string)
        if match:
            return func(match)
    
    # Try standard date formats
    date_formats = ['%Y-%m-%d', '%d/%m/%Y', '%m/%d/%Y', '%b %d, %Y', '%B %d, %Y']
    for fmt in date_formats:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue
    
    return None

def scrape_jobs_from_board(company_name, job_board_url):
    """Scrape jobs from the actual job board page"""
    print(f"\nScraping job board for {company_name}...")
    print(f"URL: {job_board_url}")
    
    html = get_page_content(job_board_url)
    if not html:
        return []
    
    soup = BeautifulSoup(html, 'html.parser')
    jobs = []
    
    # Look for job listing containers
    # Common patterns for job boards
    job_containers = []
    
    # Try different selectors
    selectors = [
        'article',
        'div[class*="job"]',
        'div[class*="position"]',
        'div[class*="opening"]',
        'li[class*="job"]',
        'tr[class*="job"]',
        'div[data-job]',
        'div[role="article"]'
    ]
    
    for selector in selectors:
        found = soup.select(selector)
        if found and len(found) > len(job_containers):
            job_containers = found
    
    # Fallback: look for links with job-like text
    if len(job_containers) < 5:
        links = soup.find_all('a', href=True)
        job_containers = []
        
        for link in links:
            text = link.get_text(strip=True)
            if len(text) > 10 and len(text) < 200:
                href = link.get('href', '').lower()
                if 'job' in href or 'position' in href or 'opening' in href:
                    job_containers.append(link)
    
    print(f"Found {len(job_containers)} potential job listings")
    
    for container in job_containers[:100]:  # Limit to first 100
        try:
            # Try to find job title
            title_element = container.find(['h2', 'h3', 'h4', 'a'])
            if not title_element:
                title_element = container
            
            title = title_element.get_text(strip=True)
            
            # Skip if title is too short or too long
            if len(title) < 5 or len(title) > 200:
                continue
            
            # Try to find link
            link_element = container.find('a', href=True)
            if link_element:
                job_url = urljoin(job_board_url, link_element.get('href'))
            else:
                job_url = job_board_url
            
            # Try to find date
            date_text = container.get_text()
            posted_date = parse_date(date_text)
            
            jobs.append({
                'company': company_name,
                'title': title,
                'url': job_url,
                'posted_date': posted_date if posted_date else datetime.now(),
                'date_string': date_text[:100] if date_text else 'Unknown'
            })
        
        except Exception as e:
            continue
    
    print(f"Extracted {len(jobs)} jobs for {company_name}")
    return jobs

def scrape_company(company_name, url):
    """Scrape a company - tries direct scraping first, then looks for job board"""
    print(f"\n{'='*60}")
    print(f"Processing: {company_name}")
    print(f"URL: {url}")
    print('='*60)
    
    # Step 1: Try scraping the URL directly
    print("\nStep 1: Trying to scrape jobs directly from this page...")
    jobs = scrape_jobs_from_board(company_name, url)
    
    # Step 2: If we didn't find many jobs, look for a job board link
    if len(jobs) < 5:
        print(f"\nOnly found {len(jobs)} jobs on main page.")
        print("Step 2: Searching for a separate job board link...")
        
        job_board_url = find_job_board_link(url)
        
        if job_board_url and job_board_url != url:
            print(f"\nStep 3: Scraping job board at: {job_board_url}")
            secondary_jobs = scrape_jobs_from_board(company_name, job_board_url)
            
            if len(secondary_jobs) > len(jobs):
                print(f"✓ Found {len(secondary_jobs)} jobs on job board (better than {len(jobs)} on main page)")
                jobs = secondary_jobs
            else:
                print(f"Job board didn't have more jobs, keeping original {len(jobs)}")
        else:
            print("No separate job board found")
    else:
        print(f"✓ Found {len(jobs)} jobs directly on the page")
    
    return jobs

def scrape_all_companies():
    """Scrape all companies and return consolidated list"""
    all_jobs = []
    
    for company in COMPANIES:
        try:
            jobs = scrape_company(company['name'], company['url'])
            all_jobs.extend(jobs)
            time.sleep(2)  # Be polite, wait between requests
        
        except Exception as e:
            print(f"Error scraping {company['name']}: {str(e)}")
            continue
    
    return all_jobs

def filter_recent_jobs(jobs, days=7):
    """Filter jobs posted in last N days"""
    cutoff_date = datetime.now() - timedelta(days=days)
    recent_jobs = [job for job in jobs if job['posted_date'] >= cutoff_date]
    return recent_jobs

def save_to_csv(jobs, filename='job_listings.csv'):
    """Save jobs to CSV file"""
    if not jobs:
        print("No jobs to save")
        return
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['company', 'title', 'url', 'posted_date', 'date_string'])
        writer.writeheader()
        writer.writerows(jobs)
    
    print(f"\nSaved {len(jobs)} jobs to {filename}")

def main():
    print("Starting job scraper...")
    print(f"Current date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Scrape all companies
    all_jobs = scrape_all_companies()
    
    # Filter to last 7 days
    recent_jobs = filter_recent_jobs(all_jobs, days=7)
    
    # Sort by date (newest first)
    recent_jobs.sort(key=lambda x: x['posted_date'], reverse=True)
    
    # Save to CSV
    save_to_csv(recent_jobs)
    
    # Print summary
    print("\n" + "="*50)
    print("SUMMARY")
    print("="*50)
    print(f"Total jobs found: {len(all_jobs)}")
    print(f"Jobs in last 7 days: {len(recent_jobs)}")
    print("\nRecent jobs by company:")
    
    company_counts = {}
    for job in recent_jobs:
        company_counts[job['company']] = company_counts.get(job['company'], 0) + 1
    
    for company, count in sorted(company_counts.items()):
        print(f"  {company}: {count}")

if __name__ == "__main__":
    main()