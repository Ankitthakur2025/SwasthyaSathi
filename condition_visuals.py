"""Original, non-diagnostic illustrations for SwasthyaSathi model labels."""
from typing import NamedTuple


class Visual(NamedTuple):
    title: str
    system: str
    focus: str
    tag: str


# IDs match diseases_list in main.py. Shared silhouettes highlight the
# relevant body system; each card names its own condition and focus.
VISUALS = {
    0: Visual("Positional vertigo (BPPV)", "ear", "Inner ear and balance", "BALANCE"),
    1: Visual("AIDS", "immune", "Immune system", "HIV"),
    2: Visual("Acne", "skin", "Skin pores and follicles", "PORES"),
    3: Visual("Alcoholic hepatitis", "liver", "Alcohol-related liver inflammation", "LIVER"),
    4: Visual("Allergy", "immune", "Immune response to allergens", "ALLERGEN"),
    5: Visual("Arthritis", "joint", "Joint inflammation", "JOINT"),
    6: Visual("Bronchial asthma", "lungs", "Bronchial airways", "AIRWAYS"),
    7: Visual("Cervical spondylosis", "spine", "Cervical spine (neck)", "NECK"),
    8: Visual("Chickenpox", "skin", "Skin illustration; see the optional photo", "VARICELLA"),
    9: Visual("Chronic cholestasis", "liver", "Bile flow and bile ducts", "BILE"),
    10: Visual("Common cold", "airway", "Nose and upper airway", "NOSE"),
    11: Visual("Dengue", "vector", "Mosquito-borne illness", "DENGUE"),
    12: Visual("Diabetes", "glucose", "Blood glucose regulation", "GLUCOSE"),
    13: Visual("Hemorrhoids", "bowel", "Veins around the anus and lower rectum", "VEINS"),
    14: Visual("Drug reaction", "immune", "A reaction to a medication", "MEDICATION"),
    15: Visual("Fungal infection", "skin", "Ringworm as one example; see the optional photo", "RINGWORM"),
    16: Visual("GERD", "stomach", "Esophagus and stomach", "REFLUX"),
    17: Visual("Gastroenteritis", "bowel", "Stomach and intestines", "GUT"),
    18: Visual("Heart attack", "heart", "Heart muscle and its blood supply", "HEART"),
    19: Visual("Hepatitis B", "liver", "Viral hepatitis affecting the liver", "TYPE B"),
    20: Visual("Hepatitis C", "liver", "Viral hepatitis affecting the liver", "TYPE C"),
    21: Visual("Hepatitis D", "liver", "Viral hepatitis affecting the liver", "TYPE D"),
    22: Visual("Hepatitis E", "liver", "Viral hepatitis affecting the liver", "TYPE E"),
    23: Visual("Hypertension", "vessel", "Blood pressure in the arteries", "PRESSURE"),
    24: Visual("Hyperthyroidism", "thyroid", "An overactive thyroid gland", "OVERACTIVE"),
    25: Visual("Hypoglycemia", "glucose", "Low blood glucose", "LOW GLUCOSE"),
    26: Visual("Hypothyroidism", "thyroid", "An underactive thyroid gland", "UNDERACTIVE"),
    27: Visual("Impetigo", "skin", "A skin infection", "SKIN"),
    28: Visual("Jaundice", "eye", "Color change in the skin or eyes", "COLOR"),
    29: Visual("Malaria", "vector", "Mosquito-borne illness", "MALARIA"),
    30: Visual("Migraine", "brain", "Brain and nervous system", "MIGRAINE"),
    31: Visual("Osteoarthritis", "joint", "Cartilage in a joint", "CARTILAGE"),
    32: Visual("Paralysis (brain hemorrhage)", "brain", "Bleeding in or around the brain", "BLEEDING"),
    33: Visual("Peptic ulcer disease", "stomach", "Stomach or upper small intestine", "ULCER"),
    34: Visual("Pneumonia", "lungs", "Lung air sacs", "AIR SACS"),
    35: Visual("Psoriasis", "skin", "Skin plaques", "PLAQUES"),
    36: Visual("Tuberculosis", "lungs", "Lungs in pulmonary tuberculosis", "TB"),
    37: Visual("Typhoid", "bowel", "Digestive tract and systemic illness", "TYPHOID"),
    38: Visual("Urinary tract infection", "urinary", "Urinary tract", "URINARY"),
    39: Visual("Varicose veins", "vessel", "Superficial veins, often in the legs", "VEINS"),
    40: Visual("Hepatitis A", "liver", "Viral hepatitis affecting the liver", "TYPE A"),
}
