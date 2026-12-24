"""Openly authored Class 6-8 English Science textbook corpus and 50-question eval set.

Provides structured paragraphs with Class, Chapter, Page, and Topic metadata
for grounded textbook retrieval, plus a fixed 50-question evaluation dataset
for measuring answer quality and tokenizer compression.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

CORPUS: List[Dict[str, object]] = [
    {
        "id": "c6_ch1_p1",
        "grade": 6,
        "chapter": "Components of Food",
        "page": 1,
        "topic": "Nutrients",
        "text": (
            "Food contains essential chemical substances called nutrients. The major nutrients "
            "are carbohydrates, proteins, fats, vitamins, and minerals. Carbohydrates and fats "
            "provide energy to the body. Proteins are needed for growth and repair of body tissues. "
            "Vitamins protect the body against diseases and keep eyes, bones, teeth, and gums healthy."
        ),
    },
    {
        "id": "c6_ch2_p4",
        "grade": 6,
        "chapter": "Sorting Materials into Groups",
        "page": 4,
        "topic": "Properties of Materials",
        "text": (
            "Materials can be grouped based on appearance, hardness, solubility, floating or sinking, "
            "and transparency. Metals usually have lustre and are hard. Substances that dissolve "
            "completely in water like salt and sugar are called soluble, while sand and oil are "
            "insoluble. Transparent materials like glass allow light to pass through clearly."
        ),
    },
    {
        "id": "c6_ch3_p9",
        "grade": 6,
        "chapter": "Separation of Substances",
        "page": 9,
        "topic": "Separation Methods",
        "text": (
            "Mixtures are separated using handpicking, threshing, winnowing, sieving, sedimentation, "
            "decantation, filtration, and evaporation. Winnowing separates heavier grain seeds from "
            "lighter husk using wind. Filtration removes insoluble solids from a liquid using a filter. "
            "Evaporation converts water into vapour to recover dissolved salts."
        ),
    },
    {
        "id": "c6_ch4_p15",
        "grade": 6,
        "chapter": "Getting to Know Plants",
        "page": 15,
        "topic": "Photosynthesis and Parts of a Plant",
        "text": (
            "Plants have roots, stems, leaves, flowers, and fruits. Roots absorb water and minerals "
            "from the soil and anchor the plant. Leaves prepare food by photosynthesis using sunlight, "
            "carbon dioxide, water, and the green pigment chlorophyll, releasing oxygen. Plants lose "
            "excess water vapour through tiny leaf pores called stomata in a process called transpiration."
        ),
    },
    {
        "id": "c6_ch5_p22",
        "grade": 6,
        "chapter": "Electricity and Circuits",
        "page": 22,
        "topic": "Electric Circuits",
        "text": (
            "An electric cell has a positive terminal and a negative terminal and produces electricity "
            "from stored chemicals. A closed electric circuit allows current to flow from the positive "
            "terminal to the negative terminal through a bulb. Conductors like copper allow current to "
            "pass through them, whereas insulators like rubber and plastic do not."
        ),
    },
    {
        "id": "c7_ch1_p2",
        "grade": 7,
        "chapter": "Nutrition in Plants",
        "page": 2,
        "topic": "Autotrophs and Heterotrophs",
        "text": (
            "Organisms that make food themselves from simple substances are called autotrophs, such as "
            "green plants. Animals and humans depend on plants for food and are called heterotrophs. "
            "During photosynthesis, solar energy is captured by chlorophyll and stored as chemical energy "
            "in carbohydrates. Carbon dioxide enters leaves through stomata surrounded by guard cells."
        ),
    },
    {
        "id": "c7_ch2_p10",
        "grade": 7,
        "chapter": "Heat",
        "page": 10,
        "topic": "Heat Transfer",
        "text": (
            "Temperature measures how hot or cold an object is using a thermometer. Heat always flows "
            "from a hotter object to a colder object. Conduction transfers heat in solids without moving "
            "particles. Convection transfers heat in liquids and gases by fluid movement. Radiation "
            "transfers heat without any medium, such as sunlight reaching Earth."
        ),
    },
    {
        "id": "c7_ch3_p17",
        "grade": 7,
        "chapter": "Acids, Bases and Salts",
        "page": 17,
        "topic": "Indicators and Neutralisation",
        "text": (
            "Acids taste sour and turn blue litmus paper red. Bases taste bitter, feel soapy, and turn "
            "red litmus paper blue. Indicators such as litmus, turmeric, and China rose petals test "
            "whether a substance is acidic or basic. When an acid reacts with a base, they neutralise "
            "each other to form salt, water, and heat."
        ),
    },
    {
        "id": "c7_ch4_p24",
        "grade": 7,
        "chapter": "Respiration in Organisms",
        "page": 24,
        "topic": "Aerobic and Anaerobic Respiration",
        "text": (
            "Cells break down glucose to release energy in a process called cellular respiration. "
            "Aerobic respiration uses oxygen to break glucose into carbon dioxide, water, and energy. "
            "Anaerobic respiration occurs without oxygen, producing alcohol in yeast and lactic acid "
            "in human muscles during heavy exercise. Breathing involves inhalation and exhalation."
        ),
    },
    {
        "id": "c7_ch5_p31",
        "grade": 7,
        "chapter": "Motion and Time",
        "page": 31,
        "topic": "Speed and Pendulum",
        "text": (
            "Speed is the total distance covered divided by the total time taken. Uniform motion occurs "
            "when an object moves in a straight line at constant speed. A simple pendulum exhibits "
            "periodic oscillatory motion, and the time taken to complete one oscillation is its time "
            "period. The SI unit of speed is metres per second."
        ),
    },
    {
        "id": "c8_ch1_p3",
        "grade": 8,
        "chapter": "Crop Production and Management",
        "page": 3,
        "topic": "Agricultural Practices",
        "text": (
            "Basic agricultural practices include soil preparation, sowing, adding manure and fertilisers, "
            "irrigation, protecting from weeds, harvesting, and storage. Kharif crops like paddy and maize "
            "are sown in the rainy season, while Rabi crops like wheat and gram are grown in winter. "
            "Drip irrigation delivers water drop by drop to roots to conserve water."
        ),
    },
    {
        "id": "c8_ch2_p11",
        "grade": 8,
        "chapter": "Microorganisms",
        "page": 11,
        "topic": "Useful and Harmful Microbes",
        "text": (
            "Microorganisms include bacteria, fungi, protozoa, algae, and viruses. Lactobacillus converts "
            "milk into curd, and yeast helps in baking and fermentation. Antibiotics kill or stop the "
            "growth of disease-causing bacteria. Vaccines stimulate the body to produce antibodies for "
            "long-term immunity against infectious diseases."
        ),
    },
    {
        "id": "c8_ch3_p19",
        "grade": 8,
        "chapter": "Force and Pressure",
        "page": 19,
        "topic": "Force and Atmospheric Pressure",
        "text": (
            "A force is a push or pull that can change the speed, direction, or shape of an object. "
            "Contact forces include muscular force and friction; non-contact forces include gravitational, "
            "magnetic, and electrostatic forces. Pressure is force acting per unit area. Smaller area "
            "produces greater pressure for the same force."
        ),
    },
    {
        "id": "c8_ch4_p27",
        "grade": 8,
        "chapter": "Light",
        "page": 27,
        "topic": "Reflection of Light",
        "text": (
            "The laws of reflection state that the angle of incidence equals the angle of reflection, "
            "and the incident ray, normal, and reflected ray all lie in the same plane. Smooth surfaces "
            "produce regular reflection, while rough surfaces produce diffused reflection. Splitting of "
            "white light into seven colours is called dispersion."
        ),
    },
    {
        "id": "c8_ch5_p35",
        "grade": 8,
        "chapter": "Sound",
        "page": 35,
        "topic": "Vibrations and Pitch",
        "text": (
            "Sound is produced by vibrating objects and needs a medium such as solid, liquid, or gas to "
            "travel; it cannot travel through a vacuum. Frequency is the number of oscillations per second, "
            "measured in hertz. Higher frequency produces a higher pitch, while larger amplitude produces "
            "a louder sound measured in decibels."
        ),
    },
]

EVAL_QUESTIONS: List[Dict[str, object]] = [
    {"id": 1, "grade": 6, "chapter": "Components of Food", "question": "What are the major nutrients in food?", "keywords": ["carbohydrates", "proteins", "fats", "vitamins", "minerals"]},
    {"id": 2, "grade": 6, "chapter": "Components of Food", "question": "Which nutrients provide energy to the body?", "keywords": ["carbohydrates", "fats", "energy"]},
    {"id": 3, "grade": 6, "chapter": "Components of Food", "question": "Why does the body need proteins?", "keywords": ["growth", "repair", "tissues"]},
    {"id": 4, "grade": 6, "chapter": "Components of Food", "question": "How do vitamins help our body?", "keywords": ["diseases", "eyes", "bones"]},
    {"id": 5, "grade": 6, "chapter": "Sorting Materials into Groups", "question": "What are soluble substances?", "keywords": ["dissolve", "water", "salt", "sugar"]},
    {"id": 6, "grade": 6, "chapter": "Sorting Materials into Groups", "question": "Give two examples of insoluble materials.", "keywords": ["sand", "oil"]},
    {"id": 7, "grade": 6, "chapter": "Sorting Materials into Groups", "question": "What is a transparent material?", "keywords": ["light", "pass", "glass"]},
    {"id": 8, "grade": 6, "chapter": "Sorting Materials into Groups", "question": "Which property describes the shine of metals?", "keywords": ["lustre", "metals"]},
    {"id": 9, "grade": 6, "chapter": "Separation of Substances", "question": "How does winnowing separate a mixture?", "keywords": ["heavier", "lighter", "husk", "wind"]},
    {"id": 10, "grade": 6, "chapter": "Separation of Substances", "question": "What is filtration used for?", "keywords": ["insoluble", "solids", "liquid", "filter"]},
    {"id": 11, "grade": 6, "chapter": "Separation of Substances", "question": "How can dissolved salt be recovered from water?", "keywords": ["evaporation", "vapour", "salt"]},
    {"id": 12, "grade": 6, "chapter": "Getting to Know Plants", "question": "What are the main functions of roots?", "keywords": ["absorb", "water", "minerals", "anchor"]},
    {"id": 13, "grade": 6, "chapter": "Getting to Know Plants", "question": "What is photosynthesis?", "keywords": ["leaves", "sunlight", "carbon dioxide", "chlorophyll", "oxygen"]},
    {"id": 14, "grade": 6, "chapter": "Getting to Know Plants", "question": "What is transpiration in plants?", "keywords": ["water vapour", "stomata", "leaves"]},
    {"id": 15, "grade": 6, "chapter": "Getting to Know Plants", "question": "Which pigment makes leaves green?", "keywords": ["chlorophyll"]},
    {"id": 16, "grade": 6, "chapter": "Electricity and Circuits", "question": "How many terminals does an electric cell have?", "keywords": ["positive", "negative", "terminal"]},
    {"id": 17, "grade": 6, "chapter": "Electricity and Circuits", "question": "What is the difference between a conductor and an insulator?", "keywords": ["current", "copper", "rubber", "plastic"]},
    {"id": 18, "grade": 6, "chapter": "Electricity and Circuits", "question": "In which direction does current flow in a closed circuit?", "keywords": ["positive", "negative", "closed"]},
    {"id": 19, "grade": 7, "chapter": "Nutrition in Plants", "question": "What are autotrophs?", "keywords": ["make food", "green plants"]},
    {"id": 20, "grade": 7, "chapter": "Nutrition in Plants", "question": "What are heterotrophs?", "keywords": ["depend", "plants", "animals"]},
    {"id": 21, "grade": 7, "chapter": "Nutrition in Plants", "question": "How does carbon dioxide enter plant leaves?", "keywords": ["stomata", "guard cells"]},
    {"id": 22, "grade": 7, "chapter": "Heat", "question": "What instrument measures temperature?", "keywords": ["thermometer"]},
    {"id": 23, "grade": 7, "chapter": "Heat", "question": "In which direction does heat flow?", "keywords": ["hotter", "colder"]},
    {"id": 24, "grade": 7, "chapter": "Heat", "question": "How is conduction different from convection?", "keywords": ["solids", "liquids", "gases"]},
    {"id": 25, "grade": 7, "chapter": "Heat", "question": "Which mode of heat transfer needs no medium?", "keywords": ["radiation", "sunlight"]},
    {"id": 26, "grade": 7, "chapter": "Acids, Bases and Salts", "question": "How do acids affect blue litmus paper?", "keywords": ["sour", "red", "litmus"]},
    {"id": 27, "grade": 7, "chapter": "Acids, Bases and Salts", "question": "How do bases taste and affect red litmus?", "keywords": ["bitter", "soapy", "blue"]},
    {"id": 28, "grade": 7, "chapter": "Acids, Bases and Salts", "question": "What happens during neutralisation?", "keywords": ["acid", "base", "salt", "water", "heat"]},
    {"id": 29, "grade": 7, "chapter": "Acids, Bases and Salts", "question": "Name three natural indicators.", "keywords": ["litmus", "turmeric", "china rose"]},
    {"id": 30, "grade": 7, "chapter": "Respiration in Organisms", "question": "What is cellular respiration?", "keywords": ["glucose", "energy"]},
    {"id": 31, "grade": 7, "chapter": "Respiration in Organisms", "question": "What is aerobic respiration?", "keywords": ["oxygen", "carbon dioxide", "water"]},
    {"id": 32, "grade": 7, "chapter": "Respiration in Organisms", "question": "What is produced during anaerobic respiration in muscles?", "keywords": ["lactic acid", "without oxygen"]},
    {"id": 33, "grade": 7, "chapter": "Motion and Time", "question": "What is the formula for speed?", "keywords": ["distance", "time"]},
    {"id": 34, "grade": 7, "chapter": "Motion and Time", "question": "What is the SI unit of speed?", "keywords": ["metres per second"]},
    {"id": 35, "grade": 7, "chapter": "Motion and Time", "question": "What is the time period of a simple pendulum?", "keywords": ["oscillation", "time"]},
    {"id": 36, "grade": 8, "chapter": "Crop Production and Management", "question": "When are Kharif crops sown?", "keywords": ["rainy", "paddy", "maize"]},
    {"id": 37, "grade": 8, "chapter": "Crop Production and Management", "question": "Give two examples of Rabi crops.", "keywords": ["wheat", "gram", "winter"]},
    {"id": 38, "grade": 8, "chapter": "Crop Production and Management", "question": "Why is drip irrigation useful?", "keywords": ["drop", "roots", "conserve water"]},
    {"id": 39, "grade": 8, "chapter": "Microorganisms", "question": "Which bacterium turns milk into curd?", "keywords": ["lactobacillus", "milk", "curd"]},
    {"id": 40, "grade": 8, "chapter": "Microorganisms", "question": "How is yeast useful in daily life?", "keywords": ["baking", "fermentation"]},
    {"id": 41, "grade": 8, "chapter": "Microorganisms", "question": "What do vaccines stimulate the body to produce?", "keywords": ["antibodies", "immunity"]},
    {"id": 42, "grade": 8, "chapter": "Force and Pressure", "question": "What can a force do to an object?", "keywords": ["push", "pull", "speed", "direction", "shape"]},
    {"id": 43, "grade": 8, "chapter": "Force and Pressure", "question": "Give two examples of non-contact forces.", "keywords": ["gravitational", "magnetic", "electrostatic"]},
    {"id": 44, "grade": 8, "chapter": "Force and Pressure", "question": "How is pressure related to area?", "keywords": ["force", "area", "smaller"]},
    {"id": 45, "grade": 8, "chapter": "Light", "question": "State the first law of reflection.", "keywords": ["angle of incidence", "angle of reflection"]},
    {"id": 46, "grade": 8, "chapter": "Light", "question": "What is the difference between regular and diffused reflection?", "keywords": ["smooth", "rough"]},
    {"id": 47, "grade": 8, "chapter": "Light", "question": "What is dispersion of light?", "keywords": ["white light", "seven colours"]},
    {"id": 48, "grade": 8, "chapter": "Sound", "question": "Can sound travel through a vacuum?", "keywords": ["medium", "vacuum"]},
    {"id": 49, "grade": 8, "chapter": "Sound", "question": "What unit is used to measure frequency of sound?", "keywords": ["hertz", "oscillations"]},
    {"id": 50, "grade": 8, "chapter": "Sound", "question": "How do frequency and amplitude affect sound?", "keywords": ["pitch", "louder", "decibels"]},
]


def save_datasets(base_dir: Path | None = None) -> None:
    """Persist the textbook corpus and 50-question eval set to JSON files."""
    data_dir = (base_dir or Path(__file__).resolve().parent.parent) / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "science_corpus.json").write_text(
        json.dumps(CORPUS, indent=2), encoding="utf-8"
    )
    (data_dir / "eval_50_questions.json").write_text(
        json.dumps(EVAL_QUESTIONS, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    save_datasets()
    print(f"Saved {len(CORPUS)} textbook passages and {len(EVAL_QUESTIONS)} eval questions.")
