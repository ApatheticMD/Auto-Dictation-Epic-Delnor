import sys
import os
print(f"SETUP: Importing csv.")
import csv

from functions import computer_control

def resource_path(relative_path):
    """
    Takes in the relative_path of the file, and converts if needed to allow compiling.
    Should use whenever importing or reading a file stored in a directory.
    Try to change to _MEIPASS2 if having import errors.
    Args:
        relative_path (string): Relative path to file of interest.

    Returns:
        String: Correct path for use raw vs compiled.
    """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

specimen_list_csv = resource_path("assets/delnorSpecimenList.csv")

typo_dict: dict = {
    "clcok": "clock",
    "clokc": "clock",
    "o'clcok": "o'clock",
    "o'clokc": "o'clock",
    "oclock": "o'clock",
    "junciton": "junction",
    "heptaic": "hepatic",
    "recatal": "rectal",
    "anestomosis": "anastomosis",
    "endometriam": "endometrium",
    "biopisies": "biopsies",
    "biopises": "biopsies",
    "distsal": "distal",
    "galbladder": "gallbladder",
    "heaptic": "hepatic",
}

acronym_dict: dict = {
    "gej": "gastroesophageal junction",
    "ge": "gastroesophageal",
    "ti": "terminal ileum",
    "bx": "biopsy",
    "bxs": "biopsies",
    "bx's": "biopsies",
    "cxbx": "cervical biopsy",
    "cx bx": "cervical biopsy",
    "cxbxs": "cervical biopsies",
    "cx bxs": "cervical biopsies",
    "lt": "left",
    "rt": "right",
    "cmfn": "cm from the nipple",
    "nme": "non-mass enhancement",
    "ecc": "endocervical curettage",
    "@": "at",
    "emb": "endometrial biopsy",
    "fn": "from the nipple",
    "t.i": "terminal ileum",
    "cx": "cervical",
    "roi#": "roi #",
    "icv": "ileocecal valve",
    "ln":"lymph node",
    "lns":"lymph nodes",
    "hx": "history",
    "emr": "endoscopic mucosal resection",
}

all_caps_list: list = [
    'leep', 'leep,',
    'roi', 'roi,',
    'ti', 'ti,',
    'mri', 'mri,',
    r'roi#[0-9]',
]

all_lower_list: list = [
    'cm', 'cm,',
    'and', 'and,',
    'at', 'at,'
    'the', 'the,',
    'from', 'from,',
    'in', 'in,',
]

special_capitalization_dict: dict = {
    "o'clock": "O'Clock",
    "non-mass": "Non-Mass"
}

synonym_dict: dict= {
    'none': [''],
    'adenoids': [''],
    'soft tissue': [''],
    'adrenal gland': [''],
    'ampulla': [''],
    'digit': [''],
    'extremity': [''],
    'anus': [''],
    'anastomosis': [''],
    'blood vessel': [''],
    'appendix': [''],
    'atrial appendage': [''],
    'bone': [''],
    'skin': [''],
    'bladder': [''],
    'body fluid': [''],
    'brain': [''],
    'branchial cleft cyst': [''],
    'breast': [''],
    'bronchus': [''],
    'joint': [''],
    'carina': [''],
    'colon': ['colonic'],
    'cervix': ['cervical'],
    'clot': [''],
    'conjunctiva': [''],
    'cornea': [''],
    'cul-de-sac': [''],
    'curettage': ['curretage', 'curetting', 'curettings'],
    'other': [''],
    'oral cavity': [''],
    'ovary': [''],
    'diaphragm': [''],
    'spine': [''],
    'pancreas': [''],
    'intestine': [''],
    'duodenum': ['duodenal', 'small bowel', 'duodenitis'],
    'ear': [''],
    'endocervix': ['endocervical'],
    'fallopian tube': [''],
    'endometrium': ['endometrial'],
    'epidural space': [''],
    'epiglottis': [''],
    'esophagus': ['esophageal'],
    'eye': [''],
    'foreign body': [''],
    'foreskin': [''],
    'gallbladder': [''],
    'stomach': ['gastric'],
    'gastroesophageal junction': [''],
    'heart': [''],
    'hemorrhoids': ['hemorrhoid'],
    'hernia sac': [''],
    'hydrocele sac': [''],
    'vaginal opening': [''],
    'ileocecal valve': [''],
    'ileum': [''],
    'kidney': [''],
    'labia': [''],
    'lacrimal sac': [''],
    'larynx': [''],
    'lip': [''],
    'liver': [''],
    'lung': [''],
    'lymph node': [''],
    'sinonasal cavity': [''],
    'mediastinum': [''],
    'meninges': [''],
    'mesentery': [''],
    'muscle': [''],
    'nail': [''],
    'nasolacrimal duct': [''],
    'nerve': [''],
    'omentum': [''],
    'orbital cavity': [''],
    'ovary and fallopian tubes': [''],
    'pancreas, duodenum, and stomach': [''],
    'parathyroid gland': [''],
    'parotid gland': [''],
    'penis': [''],
    'perianal region': [''],
    'pericardium': [''],
    'perineum': [''],
    'peritoneum': [''],
    'pharynx': [''],
    'pituitary gland': [''],
    'placenta': [''],
    'pleura': [''],
    'products of conception': [''],
    'prostate': [''],
    'prostate and bladder': [''],
    'rectum': ['rectal'],
    'retroperitoneum': [''],
    'salivary gland': [''],
    'scrotum': [''],
    'seminal vesicle': [''],
    'septum': [''],
    'serosa': [''],
    'sinus contents': [''],
    'small bowel': [''],
    'spermatocele': [''],
    'spleen': [''],
    'stoma': [''],
    'synovium': [''],
    'tooth': [''],
    'tendon': [''],
    'testis': [''],
    'thymus': [''],
    'thyroid gland': [''],
    'tongue': [''],
    'tonsil': [''],
    'trachea': [''],
    'umbilical cord': [''],
    'ureter': [''],
    'urethra': [''],
    'uterus': [''],
    'uvula': [''],
    'vagina': [''],
    'spermatic cord': [''],
    'vas deferens': [''],
    'vocal cord': [''],
    'vulva': [''],
}

class SpecimenTemplates:
  
    def __init__(self):
        self.signout_template_file = specimen_list_csv
        self.specimen_dict = {}
        self.raw_to_dict()
           
    def raw_to_dict(self):
        temp_dict = {}
        with open(self.signout_template_file, "r") as csvfile:
            file = csv.reader(csvfile, dialect = 'excel')
            next(file, None)
            for row in file:
                specimen_name = row[0].lower().strip()
                specimen_type = row[1].lower().strip()
                organ = row[2].strip()
                procedure = row[3].lower().strip()
                if row[4] == "None":
                    smartlist = None
                else:
                    smartlist = row[4].strip()
                gross_default = row[5].lower().strip()
                
                temp_dict[specimen_name] = specimen_type, organ, procedure, smartlist, gross_default
        self.specimen_dict = temp_dict        
        return self.specimen_dict
    
    def specimen_type_to_procedures(self, specimen_name):
        
        self.same_specimen_type = []
        
        try:
            specimen_type_to_match = self.specimen_dict[specimen_name][0]
        except:
            print(f"ERROR in specimen_type_to_procedures: Specimen name ({specimen_name}) not found in the specimen list.")
            self.same_specimen_type = ["biopsy","excision","resection"]
            return self.same_specimen_type
        
        self.same_specimen_type.append(self.specimen_dict[specimen_name][2])
        for item in self.specimen_dict:
            if self.specimen_dict[item][0] == specimen_type_to_match and self.specimen_dict[item][1] == self.specimen_dict[specimen_name][1]:
                if self.specimen_dict[item][2] not in self.same_specimen_type:
                    self.same_specimen_type.append(self.specimen_dict[item][2])
        
        if "biopsy" not in self.same_specimen_type:
            self.same_specimen_type.append("biopsy")
        if "excision" not in self.same_specimen_type:
            self.same_specimen_type.append("excision")
        if "resection" not in self.same_specimen_type:
            self.same_specimen_type.append("resection")
        
        self.same_specimen_type[1:] = sorted(self.same_specimen_type[1:])    
        return self.same_specimen_type
    
    def specimen_name_to_organ_and_procedure(self, specimen_name):
        
        self.specimen_organ_and_procedure = []
        
        try:
            specimen_info_list = self.specimen_dict[specimen_name]
        except:
            print(f"ERROR in specimen_name_to_organ_and_procedure: Specimen name ({specimen_name}) not found in the specimen list.")
            self.specimen_organ_and_procedure = ["***", "***"]  
            return self.specimen_organ_and_procedure
        
        self.specimen_organ_and_procedure = specimen_info_list[1], specimen_info_list[2]
        return  self.specimen_organ_and_procedure
    
    def specimen_name_to_smartlist(self, specimen_name):
            
        self.smartlist = []
        
        try:
            specimen_info_list = self.specimen_dict[specimen_name.lower()]
        except:
            print(f"ERROR in specimen_name_to_smartlist: Specimen name ({specimen_name}) not found in the specimen list.")
            self.smartlist = [None]
            return self.smartlist
        
        self.smartlist = specimen_info_list[3]
        return  self.smartlist
    
    def print_organs(self):
        organ_list = []
        for key in self.specimen_dict:
            organ = self.specimen_dict[key][1]
            if organ not in organ_list:
                organ_list.append(organ)
                print(organ)
        
class SignoutCleanup:
        
    def __init__(self, template_dict):
        self.template_dict = template_dict
        self.typo_dict = typo_dict
        self.acronym_dict = acronym_dict
        self.all_caps_list = all_caps_list
        self.all_lower_list = all_lower_list
        self.special_cap_dict = special_capitalization_dict
        self.synonym_dict = synonym_dict
        self.st = SpecimenTemplates()
    
    def fix_typos(self):
        typo_list = list(self.typo_dict)
        for key in self.template_dict:
            description_list = []
            description = self.template_dict[key][1]
            description_words = description.split(" ")
            for word in description_words:
                word = word.lower()
                if word in typo_list:
                    print(f"INFO: Corrected an identified typo: '{word}' corrected to '{self.typo_dict[word]}'")
                    description_list.append(self.typo_dict[word])
                else:
                    description_list.append(word)
                self.template_dict[key] = (self.template_dict[key][0], (" ").join(description_list))
                
    def expand_acronyms(self):
        acronym_list = list(self.acronym_dict)
        for key in self.template_dict:
            description_list = []
            description = self.template_dict[key][1]
            description_words = description.split(" ")
            for word in description_words:
                check_word = word.lower().strip().strip(",").strip("'").strip('"').strip(".")
                if check_word in acronym_list:
                    print(f"INFO: Expanded an identified acronym: '{word}' corrected to '{self.acronym_dict[check_word]}'")
                    description_list.append(self.acronym_dict[check_word])
                else:
                    description_list.append(word)
                self.template_dict[key] = (self.template_dict[key][0], (" ").join(description_list))
    
    def handle_capitalization(self):
        uppercase_list = self.all_caps_list
        lowercase_list = self.all_lower_list
        for key in self.template_dict:
            description_list: list = []
            description = self.template_dict[key][1]
            description_words = description.split(" ")
            for word in description_words:
                check_word = word.lower()
                if check_word in uppercase_list:
                    description_list.append(word.upper())
                elif word in lowercase_list:
                    description_list.append(word.lower())
                else:
                    description_list.append(word.capitalize())
                self.template_dict[key] = (self.template_dict[key][0], (" ").join(description_list))
        
    def special_capitalization(self):
        special_cap_list = list(self.special_cap_dict)
        for key in self.template_dict:
            description_list = []
            description = self.template_dict[key][1]
            description_words = description.split(" ")
            for word in description_words:
                check_word = word.lower()
                if check_word in special_cap_list:
                    print(f"INFO: Found a special capitalization case: '{word}' corrected to '{self.special_cap_dict[check_word]}'")
                    description_list.append(self.special_cap_dict[check_word])
                else:
                    description_list.append(word)
                self.template_dict[key] = (self.template_dict[key][0], (" ").join(description_list))
    
    def special_cleanup(self):
        for key in self.template_dict:
            description = self.template_dict[key][1].lower()
            if " to r/o" in description:
                description = description.split("to r/o")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " r/o" in description:
                description = description.split("r/o")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " to r.o." in description:
                description = description.split(" to r.o.")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " r.o." in description:
                description = description.split(" r.o.")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " to r.o" in description:
                description = description.split(" to r.o")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " r.o" in description:
                description = description.split(" r.o")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " for celiac" in description:
                description = description.split(" for celiac")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " for h. pylori" in description:
                description = description.split(" for h. pylori")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " for h pylori" in description:
                description = description.split(" for h pylori")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " to h. pylori" in description:
                description = description.split(" to h. pylori")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " for history of" in description:
                description = description.split(" for history of")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " history of" in description:
                description = description.split(" history of")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif " for microscopic" in description:
                description = description.split(" for microscopic")
                self.template_dict[key] = self.template_dict[key][0], description[0]
            elif "send to histology" in description:
                description = description.split("send to histology")
                self.template_dict[key] = self.template_dict[key][0], description[0]
                
            description = self.template_dict[key][1].lower()
            temp_list = []
            
            description_words = description.split(" ")
            if description_words[0] == "and":
                print(f"INFO: Found a special case: deleting leading word {description_words[0]}")
                description_words = description_words[1:]
            
            for word in description_words:
                if word == "biopsies":
                    word = "biopsy"
                temp_list.append(word)
            self.template_dict[key] = self.template_dict[key][0], (" ").join(temp_list)
    
    def organ_specific_cleanup(self):
        for key in self.template_dict:
            specimen_name = self.template_dict[key][0].lower().strip()
            template = self.st.specimen_name_to_organ_and_procedure(specimen_name=specimen_name)
            organ = template[0].strip()
            if organ == "None":
                pass
            if organ == "Adenoids":
                pass
            if organ == "Soft Tissue":
                pass
            if organ == "Adrenal gland":
                pass
            if organ == "Ampulla":
                pass
            if organ == "Digit":
                pass
            if organ == "Extremity":
                pass
            if organ == "Anus":
                pass
            if organ == "Anastomosis":
                pass
            if organ == "Blood vessel":
                pass
            if organ == "Appendix":
                pass
            if organ == "Atrial Appendage":
                pass
            if organ == "Bone":
                pass
            if organ == "Skin":
                pass
            if organ == "Bladder":
                pass
            if organ == "Body fluid":
                pass
            if organ == "Brain":
                pass
            if organ == "Branchial cleft cyst":
                pass
            if organ == "Breast":
                description_list = []
                description = self.template_dict[key][1]
                description_words = description.split(" ")
                for word in description_words:
                    if word.lower() == "right" or word.lower() == "left":
                        description_list.insert(0, f"{word},")
                    else:
                        description_list.append(word)
                self.template_dict[key] = (self.template_dict[key][0], (" ").join(description_list))
                        
            if organ == "Bronchus":
                pass
            if organ == "Joint":
                pass
            if organ == "Carina":
                pass
            if organ == "Colon":
                pass
            if organ == "Cervix":
                pass
            if organ == "Clot":
                pass
            if organ == "Conjunctiva":
                pass
            if organ == "Cornea":
                pass
            if organ == "Cul-de-sac":
                pass
            if organ == "Other":
                pass
            if organ == "Oral Cavity":
                pass
            if organ == "Ovary":
                pass
            if organ == "Diaphragm":
                pass
            if organ == "Spine":
                pass
            if organ == "Pancreas":
                pass
            if organ == "Intestine":
                pass
            if organ == "Duodenum":
                description_list = []
                description = self.template_dict[key][1].lower().strip()
                description_words = description.split(" ")
                if "small" and "bowel" in description_words:
                    for word in description_words:
                        if word == "small":
                            pass
                        elif word == "bowel":
                            pass
                        else:
                            description_list.append(word)
                    self.template_dict[key] = (self.template_dict[key][0], (" ").join(description_list))
                    
            if organ == "Ear":
                pass
            if organ == "Endocervix":
                pass
            if organ == "Fallopian Tube":
                pass
            if organ == "Endometrium":
                pass
            if organ == "Epidural Space":
                pass
            if organ == "Epiglottis":
                pass
            if organ == "Esophagus":
                pass
            if organ == "Eye":
                pass
            if organ == "Foreign body":
                pass
            if organ == "Foreskin":
                pass
            if organ == "Gallbladder":
                pass
            if organ == "Stomach":
                description = self.template_dict[key][1].lower().strip()

                if "antrum body" in description:
                    description = description.replace("antrum body", "antrum and body")

                self.template_dict[key] = (self.template_dict[key][0], description)
            if organ == "Gastroesophageal Junction":
                pass
            if organ == "Heart":
                pass
            if organ == "Hemorrhoids":
                pass
            if organ == "Hernia Sac":
                pass
            if organ == "Hydrocele Sac":
                pass
            if organ == "Vaginal Opening":
                pass
            if organ == "Ileocecal Valve":
                pass
            if organ == "Ileum":
                pass
            if organ == "Kidney":
                pass
            if organ == "Labia":
                pass
            if organ == "Lacrimal Sac":
                pass
            if organ == "Larynx":
                pass
            if organ == "Lip":
                pass
            if organ == "Liver":
                pass
            if organ == "Lung":
                pass
            if organ == "Lymph Node":
                pass
            if organ == "Sinonasal Cavity":
                pass
            if organ == "Mediastinum":
                pass
            if organ == "Meninges":
                pass
            if organ == "Mesentery":
                pass
            if organ == "Muscle":
                pass
            if organ == "Nail":
                pass
            if organ == "Nasolacrimal Duct":
                pass
            if organ == "Nerve":
                pass
            if organ == "Omentum":
                pass
            if organ == "Orbital Cavity":
                pass
            if organ == "Ovary and Fallopian Tubes":
                pass
            if organ == "Parathyroid Gland":
                pass
            if organ == "Parotid Gland":
                pass
            if organ == "Penis":
                pass
            if organ == "Perianal Region":
                pass
            if organ == "Pericardium":
                pass
            if organ == "Perineum":
                pass
            if organ == "Peritoneum":
                pass
            if organ == "Pharynx":
                pass
            if organ == "Pituitary Gland":
                pass
            if organ == "Placenta":
                pass
            if organ == "Pleura":
                pass
            if organ == "Products of Conception":
                pass
            if organ == "Prostate":
                pass
            if organ == "Prostate and Bladder":
                pass
            if organ == "Rectum":
                pass
            if organ == "Retroperitoneum":
                pass
            if organ == "Salivary Gland":
                pass
            if organ == "Scrotum":
                pass
            if organ == "Seminal Vesicle":
                pass
            if organ == "Septum":
                pass
            if organ == "Serosa":
                pass
            if organ == "Sinus Contents":
                pass
            if organ == "Small Bowel":
                pass
            if organ == "Spermatocele":
                pass
            if organ == "Spleen":
                pass
            if organ == "Stoma":
                pass
            if organ == "Synovium":
                pass
            if organ == "Tooth":
                pass
            if organ == "Tendon":
                pass
            if organ == "Testis":
                pass
            if organ == "Thymus":
                pass
            if organ == "Thyroid Gland":
                pass
            if organ == "Tongue":
                pass
            if organ == "Tonsil":
                pass
            if organ == "Trachea":
                pass
            if organ == "Umbilical Cord":
                pass
            if organ == "Ureter":
                pass
            if organ == "Urethra":
                pass
            if organ == "Uterus":
                pass
            if organ == "Uvula":
                pass
            if organ == "Vagina":
                pass
            if organ == "Spermatic Cord":
                pass
            if organ == "Vas Deferens":
                pass
            if organ == "Vocal Cord":
                pass
            if organ == "Vulva":
                pass
            if organ == "Pancreas, Duodenum, and Stomach":
                pass
    
    def remove_duplicate_word(self, list1, list2):
        rtn= [x for x in list2 if x not in list1]
        return rtn

    def keep_duplicate_word(self, list1, list2):
        rtn= [x for x in list1 if x in list2]
        return rtn
   
    def remove_duplicate_words(self):
        for key in self.template_dict:
            specimen_name = self.template_dict[key][0].lower()
            template = self.st.specimen_name_to_organ_and_procedure(specimen_name=specimen_name)
        
            organ = template[0].lower().strip()
            if organ == "none": 
                organ = None
            if organ == "other": 
                organ = "***"
            try:
                organ_words = list(organ.split(" "))
                organ_words = organ_words + self.synonym_dict[organ]
            except:
                organ_words = [""]
            
            description = self.template_dict[key][1].lower().strip()
            description_words = list(description.split(" "))
            
            procedure = template[1].lower().strip()
            try:
                procedure_words = list(procedure.split(" "))
            except:
                procedure_words = [""]
                
            if procedure == "other":
                procedure = "***"
                            
            if procedure == "none": 
                procedure = None
                try:
                    cleaned_description1 = self.remove_duplicate_word(organ_words, description_words)
                    self.template_dict[key] = (self.template_dict[key][0], (" ").join(cleaned_description1))
                    return self.template_dict
                except:
                    return None
                
            if organ == None:
                try:
                    cleaned_description2 = self.remove_duplicate_word(procedure_words, description_words)
                    self.template_dict[key] = (self.template_dict[key][0], (" ").join(cleaned_description2))
                    return self.template_dict
                except:
                    return None
            try:
                cleaned_description1 = self.remove_duplicate_word(organ_words, description_words)
            except:
                cleaned_description1 = None
            try:
                cleaned_description2 = self.remove_duplicate_word(procedure_words, description_words)
            except:
                cleaned_description2 = None
            try:
                cleaned_description3 = self.keep_duplicate_word(cleaned_description1, cleaned_description2)
            except:
                cleaned_description3 = None
            
            self.template_dict[key] = (self.template_dict[key][0], (" ").join(cleaned_description3))
        return self.template_dict  
    
    def strip_description(self):
        for key in self.template_dict:
            self.template_dict[key] = (self.template_dict[key][0], self.template_dict[key][1].strip(",").strip().strip("'").strip('"'))
    
    def initial_cleanup(self):
        self.fix_typos()
        self.expand_acronyms()
        self.strip_description()
        self.special_cleanup()
        self.strip_description()
        self.organ_specific_cleanup()
        self.strip_description()
        self.remove_duplicate_words()
        self.strip_description()
        self.special_cleanup()
        self.strip_description()
        return self.template_dict

    def final_cleanup(self):
        self.strip_description()
        self.handle_capitalization()
        self.special_capitalization()
        return self.template_dict

    def build_signout_template(self):
        self.return_dict: dict = {}
        print(f"INFO: Initial cleanup: {self.initial_cleanup()}")
        print(f"INFO: Final cleanup: {self.final_cleanup()}")
        for key in self.template_dict:
            specimen_name = self.template_dict[key][0].strip()
            template = self.st.specimen_name_to_organ_and_procedure(specimen_name=specimen_name.lower())
            organ = template[0].strip()
            if organ.lower() == "other": 
                organ = "***"
            if organ.lower() == "none": 
                organ = None
            description = self.template_dict[key][1].strip()
            
            procedure = template[1].strip()
            if procedure.lower() == "other":
                procedure = "***"
            if procedure.lower() == "none": 
                procedure = None
            
            if description and organ and procedure:
                self.return_dict[key] = (f"{organ.title()}, {description}, {procedure.title()}:")
            elif description and procedure:
                self.return_dict[key] = (f"{description}, {procedure.title()}:")
            elif description and organ:
                self.return_dict[key] = (f"{organ.title()}, {description}:")
            else:
                self.return_dict[key] = (f"{organ.title()}, {procedure.title()}:")
        return self.return_dict
    
    def pull_smartlist(self, specimen_name):
        smartlist = None
        smartlist = self.st.specimen_name_to_smartlist(specimen_name)
        return smartlist
    
    def signout_dict_to_string(self):
        return_string = ""
        signout_format = "\t– "
        smart_template = True
        editable_field = "***"
        if computer_control.get_username() == "NM347247":
            print(f"Greetings, Creator")
            signout_format = "   -"
            smart_template = False
        for key in self.return_dict:
            specimen_name = self.template_dict[key][0].strip()
            smartlist = self.pull_smartlist(specimen_name)
            if smartlist:
                if smart_template:
                    print(f"INFO: Smartlist identified for specimen({specimen_name}): {smartlist}")
                    return_string = return_string + f"{key}: {self.return_dict[key]}\n{signout_format}{smartlist}\n\n"
                else:
                    print(f"INFO: Smartlists disabled for user, using default.")
                    return_string = return_string + f"{key}: {self.return_dict[key]}\n{signout_format}{editable_field}\n\n"
            else:
                print(f"INFO: No smartlist identified for specimen ({specimen_name})")
                return_string = return_string + f"{key}: {self.return_dict[key]}\n{signout_format}{editable_field}\n\n"
        return return_string.strip()
            
def main():

    test_dict = {'A': ('Placenta (28+ weeks)', '37.4 Week'), 'B': ['Gastric biopsies', 'Rt stomach, r/o h. pylori'], 'C': ['leep', 'leep stitch at 12 clock'], 'D': ['Breast mastectomy', "12 CM breast lesion"]}
    st = SpecimenTemplates()
    sc = SignoutCleanup(template_dict=test_dict)
    sc.build_signout_template()
    print(sc.signout_dict_to_string())

if __name__ == "__main__":
    main()