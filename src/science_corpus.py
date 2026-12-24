"""Openly authored Class 6-8 English Science textbook corpus and 50-question eval set.

Provides structured paragraphs with Class, Chapter, Page, and Topic metadata
for grounded textbook retrieval, SentencePiece BPE training, and tiny-LM
training, plus a fixed 50-question evaluation dataset.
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
            "provide energy to the body. Foods rich in carbohydrates include rice, wheat, potatoes, "
            "and maize, while fats are found in oils, butter, ghee, and nuts. Fats actually give "
            "more energy than carbohydrates for the same mass, but excess fat can harm health. "
            "Proteins are needed for growth and repair of body tissues and are called body-building "
            "foods. Pulses, beans, milk, eggs, fish, and meat are good sources of protein. "
            "Vitamins protect the body against diseases and keep eyes, bones, teeth, and gums healthy. "
            "Vitamin A supports healthy vision, vitamin C helps fight infections, and vitamin D "
            "helps the body absorb calcium for strong bones and teeth. Minerals such as iron, calcium, "
            "iodine, and phosphorus are needed in small quantities for proper growth and good health. "
            "Dietary fibres, also called roughage, and water do not provide nutrients directly, but "
            "roughage helps remove undigested food and water helps absorb nutrients and regulate "
            "body temperature. A balanced diet contains all nutrients in the right proportions."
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
            "and transparency. Grouping similar objects together makes it easier to study their "
            "properties and select the right material for a given purpose. Metals such as copper, "
            "iron, aluminium, and gold usually have lustre and are hard, whereas materials like wood "
            "and chalk lack shine. Hardness tells us whether a material can be compressed or scratched "
            "easily; cotton and sponge are soft, while stone and iron are hard. Substances that "
            "dissolve completely in water like salt, sugar, and vinegar are called soluble, while "
            "sand, chalk powder, sawdust, and oil are insoluble in water. Objects lighter than water "
            "such as dry leaves and wooden blocks float, while heavy coins and stones sink. "
            "Transparent materials like clear glass and air allow light to pass through clearly so "
            "objects behind them are visible. Translucent materials such as oiled paper and frosted "
            "glass allow only part of the light through, and opaque materials such as wood and metal "
            "block light completely."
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
            "decantation, filtration, and evaporation. Handpicking removes slightly larger impurities "
            "such as small stones from rice or pulses. Threshing separates grain seeds from harvested "
            "stalks by beating or using machines. Winnowing separates heavier grain seeds from lighter "
            "husk using wind or blowing air. Sieving separates components of different sizes using "
            "fine holes, such as removing bran from flour or pebbles from sand. When a heavier "
            "insoluble solid settles at the bottom of a liquid, the process is called sedimentation, "
            "and carefully pouring off the clear upper liquid is decantation. Filtration removes "
            "insoluble solids from a liquid using a filter paper or fine cloth with tiny pores. "
            "Evaporation converts water into vapour on heating or sunlight exposure to recover "
            "dissolved salts from seawater. Condensation turns water vapour back into liquid water "
            "on cooling. A saturated solution cannot dissolve any more solute at that temperature."
        ),
    },
    {
        "id": "c6_ch4_p15",
        "grade": 6,
        "chapter": "Getting to Know Plants",
        "page": 15,
        "topic": "Photosynthesis and Parts of a Plant",
        "text": (
            "Plants have roots, stems, leaves, flowers, and fruits. Based on height and stem type, "
            "plants are classified as herbs, shrubs, and trees. Roots absorb water and minerals from "
            "the soil and anchor the plant firmly in the ground. Tap roots have one main root with "
            "smaller side roots, while fibrous roots form a bunch of similar thin roots. The stem "
            "supports branches and leaves and conducts water upward from the roots and food to other "
            "parts of the plant. Leaves prepare food by photosynthesis using sunlight, carbon dioxide, "
            "water, and the green pigment chlorophyll, releasing oxygen into the air. The network of "
            "lines on a leaf is called venation, which may be reticulate or parallel. Plants lose "
            "excess water vapour through tiny leaf pores called stomata in a process called "
            "transpiration, which helps cool the leaf and pull water upward. Flowers are the "
            "reproductive parts of a plant and contain sepals, petals, stamens, and a pistil with an "
            "ovary containing ovules that later develop into seeds."
        ),
    },
    {
        "id": "c6_ch5_p22",
        "grade": 6,
        "chapter": "Electricity and Circuits",
        "page": 22,
        "topic": "Electric Circuits",
        "text": (
            "An electric cell has a positive terminal marked with a plus sign and a negative terminal "
            "marked with a minus sign, and it produces electricity from stored chemicals. When the "
            "chemicals inside the cell are used up, the cell stops supplying current and must be "
            "replaced. An electric bulb contains a thin glowing wire called a filament supported by "
            "thick wires connected to two terminals; if the filament breaks, the bulb is fused. "
            "A closed electric circuit provides a complete path allowing current to flow from the "
            "positive terminal to the negative terminal through the bulb. A switch is a simple device "
            "that either breaks the circuit to stop current or completes the circuit to turn the bulb "
            "on. Conductors like copper, aluminium, iron, and silver allow electric current to pass "
            "through them easily and are used to make wires. Insulators like rubber, plastic, wood, "
            "and glass do not allow current to pass through and are used to cover wires and handles "
            "so people are protected from electric shocks."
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
            "green plants and certain algae. Animals and humans depend on plants directly or indirectly "
            "for food and are called heterotrophs. During photosynthesis, solar energy is captured by "
            "the green pigment chlorophyll and stored as chemical energy in carbohydrates such as starch. "
            "Water and minerals are absorbed by roots and transported through vessels to the leaves. "
            "Carbon dioxide enters leaves through tiny pores called stomata surrounded by guard cells "
            "that control opening and closing. Oxygen is released as a by-product during photosynthesis. "
            "Some plants lack chlorophyll and depend on other modes of nutrition: parasitic plants like "
            "Cuscuta take ready-made food from host plants, insectivorous plants like the pitcher plant "
            "trap insects for nitrogen, and saprotrophs like fungi absorb nutrients from dead and "
            "decaying matter. In symbiosis, two organisms live together and share shelter and nutrients."
        ),
    },
    {
        "id": "c7_ch2_p10",
        "grade": 7,
        "chapter": "Heat",
        "page": 10,
        "topic": "Heat Transfer",
        "text": (
            "Temperature is a reliable measure of how hot or cold an object is, and it is measured "
            "using a thermometer. A clinical thermometer measures human body temperature between "
            "35 degrees Celsius and 42 degrees Celsius, whereas a laboratory thermometer covers a wider "
            "range from minus 10 degrees Celsius to 110 degrees Celsius. Heat always flows from a hotter "
            "object to a colder object until both reach the same temperature. There are three modes of "
            "heat transfer: conduction, convection, and radiation. Conduction transfers heat in solids "
            "from the hotter end to the colder end without moving the particles themselves; metals are "
            "good conductors of heat, while wood and plastic are poor conductors or insulators. "
            "Convection transfers heat in liquids and gases by the actual movement of warm rising and "
            "cool sinking fluid, creating sea breezes during the day and land breezes at night. "
            "Radiation transfers heat without any material medium, such as sunlight reaching Earth "
            "through space. Dark colours absorb more radiation while light colours reflect more heat."
        ),
    },
    {
        "id": "c7_ch3_p17",
        "grade": 7,
        "chapter": "Acids, Bases and Salts",
        "page": 17,
        "topic": "Indicators and Neutralisation",
        "text": (
            "Acids taste sour and turn blue litmus paper red. Common natural acids include citric acid "
            "in lemons and oranges, lactic acid in curd, acetic acid in vinegar, and tartaric acid in "
            "tamarind. Bases taste bitter, feel soapy to touch, and turn red litmus paper blue. "
            "Examples of bases are baking soda, soap solution, lime water, and milk of magnesia. "
            "Indicators such as litmus extracted from lichens, turmeric, and China rose petals test "
            "whether a substance is acidic or basic by changing colour. China rose indicator turns "
            "acidic solutions dark pink and basic solutions green, while turmeric turns reddish-brown "
            "in basic soap solutions. When an acid reacts with a base in the right proportion, they "
            "neutralise each other to form salt, water, and heat. Neutralisation plays an important role "
            "in everyday life: antacids neutralise excess stomach acid during indigestion, baking soda "
            "soothes acidic ant bites, and farmers treat overly acidic soil with quick lime or slaked lime."
        ),
    },
    {
        "id": "c7_ch4_p24",
        "grade": 7,
        "chapter": "Respiration in Organisms",
        "page": 24,
        "topic": "Aerobic and Anaerobic Respiration",
        "text": (
            "Every cell in an organism needs energy to perform functions like nutrition, transport, "
            "excretion, and reproduction. Cells break down glucose to release energy in a process called "
            "cellular respiration. Aerobic respiration uses oxygen to completely break down glucose into "
            "carbon dioxide, water, and a large amount of energy. Anaerobic respiration occurs without "
            "oxygen; in yeast it converts glucose into alcohol, carbon dioxide, and energy, which makes "
            "yeast useful for brewing and baking. During heavy exercise when muscles temporarily lack "
            "oxygen, human muscle cells perform anaerobic respiration and produce lactic acid, which "
            "causes muscle cramps. Breathing is a physical process involving inhalation of oxygen-rich "
            "air and exhalation of carbon-dioxide-rich air. When we inhale, the ribs move upward and "
            "outward and the diaphragm moves down, increasing chest cavity volume. Different animals "
            "breathe with different organs: fish use gills, earthworms use moist skin, and insects use "
            "a network of air tubes called tracheae."
        ),
    },
    {
        "id": "c7_ch5_p31",
        "grade": 7,
        "chapter": "Motion and Time",
        "page": 31,
        "topic": "Speed and Pendulum",
        "text": (
            "Motion is the change in position of an object with time. Speed is the total distance "
            "covered divided by the total time taken. The SI unit of speed is metres per second, while "
            "larger speeds for vehicles are often expressed in kilometres per hour. A speedometer "
            "measures the speed of a moving vehicle, and an odometer records the total distance travelled. "
            "Uniform motion occurs when an object moves in a straight line at a constant speed, so its "
            "distance-time graph is a straight line. Non-uniform motion occurs when the speed keeps "
            "changing. A simple pendulum consists of a small metallic bob suspended by a thread and "
            "exhibits periodic oscillatory motion. One complete to-and-fro motion of the bob is called "
            "one oscillation, and the time taken to complete one oscillation is its time period. "
            "The time period of a pendulum depends on its length and stays nearly constant for a fixed "
            "length, which is why pendulum clocks were historically used to keep accurate time."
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
            "irrigation, protecting from weeds, harvesting, and safe storage. Kharif crops like paddy, "
            "maize, soyabean, groundnut, and cotton are sown in the rainy season between June and "
            "September. Rabi crops like wheat, gram, pea, mustard, and linseed are grown in the winter "
            "season between October and March. Ploughing and tilling loosen the soil so roots breathe "
            "easily and earthworms can enrich it with humus. Manure is an organic substance obtained from "
            "decomposed plant and animal waste that improves soil texture and water retention, whereas "
            "chemical fertilisers supply specific nutrients like nitrogen, phosphorus, and potassium. "
            "Traditional irrigation methods use pulleys, chains, and levers, while modern methods save "
            "water: sprinkler systems suit uneven land and drip irrigation delivers water drop by drop "
            "directly to plant roots to conserve water. Weeds are unwanted plants removed by weeding or "
            "weedicides before harvest. Grains are dried in the sun and stored in silos or granaries."
        ),
    },
    {
        "id": "c8_ch2_p11",
        "grade": 8,
        "chapter": "Microorganisms",
        "page": 11,
        "topic": "Useful and Harmful Microbes",
        "text": (
            "Microorganisms are tiny living organisms invisible to the naked eye and include bacteria, "
            "fungi, protozoa, algae, and viruses. Viruses reproduce only inside the cells of a host "
            "organism. Many microorganisms are beneficial: Lactobacillus bacteria convert warm milk into "
            "curd, and yeast helps in baking bread and fermentation of sugar into alcohol. Rhizobium "
            "bacteria living in root nodules of leguminous plants fix atmospheric nitrogen and increase "
            "soil fertility. Antibiotics such as penicillin and streptomycin are medicines that kill or "
            "stop the growth of disease-causing bacteria, though they do not work against viral colds "
            "or flu. Vaccines introduce weakened or dead microbes to stimulate the body to produce "
            "antibodies for long-term immunity against infectious diseases like polio, smallpox, and "
            "tuberculosis. Harmful microbes called pathogens cause diseases spread by air, water, food, "
            "or carriers like houseflies and female Anopheles mosquitoes carrying malaria. Food is "
            "preserved using salt, sugar, oil, pasteurisation, refrigeration, and airtight packaging."
        ),
    },
    {
        "id": "c8_ch3_p19",
        "grade": 8,
        "chapter": "Force and Pressure",
        "page": 19,
        "topic": "Force and Atmospheric Pressure",
        "text": (
            "A force is a push or pull resulting from an interaction between two objects. A force can "
            "change the state of motion, speed, direction, or shape of an object. Forces acting in the "
            "same direction add together, while opposite forces reduce each other; the net force is "
            "their difference. Contact forces act only when objects physically touch and include muscular "
            "force and friction, which always opposes motion. Non-contact forces act from a distance "
            "without physical touch and include gravitational force, magnetic force, and electrostatic "
            "force. Pressure is defined as force acting per unit area, so pressure equals force divided "
            "by area. For the same applied force, a smaller contact area produces greater pressure; "
            "this explains why sharp knives cut easily and why wide school bag straps feel comfortable. "
            "Liquids and gases also exert pressure on the walls of their containers, and liquid pressure "
            "increases with depth. The envelope of air around Earth exerts atmospheric pressure, which "
            "helps liquid rise in a straw and keeps suction cups stuck firmly to smooth walls."
        ),
    },
    {
        "id": "c8_ch4_p27",
        "grade": 8,
        "chapter": "Light",
        "page": 27,
        "topic": "Reflection of Light",
        "text": (
            "Light travels in straight lines and enables us to see objects when it reflects off their "
            "surfaces into our eyes. The laws of reflection state that the angle of incidence equals the "
            "angle of reflection, and the incident ray, the normal at the point of incidence, and the "
            "reflected ray all lie in the same plane. In a plane mirror, the image formed is upright, "
            "of the same size as the object, at the same distance behind the mirror, and shows lateral "
            "inversion where left appears right. Smooth, polished surfaces like mirrors produce regular "
            "reflection with parallel reflected rays, while rough surfaces like paper produce diffused "
            "or irregular reflection. Multiple mirrors placed at an angle create many images, a "
            "principle used in kaleidoscopes and periscopes. Splitting of white light into its seven "
            "constituent colours—violet, indigo, blue, green, yellow, orange, and red—is called "
            "dispersion, and a natural rainbow is formed by dispersion of sunlight through raindrops. "
            "The human eye focuses light through a lens onto the light-sensitive retina."
        ),
    },
    {
        "id": "c8_ch5_p35",
        "grade": 8,
        "chapter": "Sound",
        "page": 35,
        "topic": "Vibrations and Pitch",
        "text": (
            "Sound is produced by vibrating objects such as stretched strings, drum membranes, and the "
            "vocal cords inside the human larynx. Sound needs a material medium such as a solid, liquid, "
            "or gas to travel from one place to another; it cannot travel through a vacuum. Sound travels "
            "fastest through solids, slower through liquids, and slowest through gases. Frequency is the "
            "number of oscillations completed per second and is measured in hertz. A higher frequency "
            "produces a higher pitch or shriller sound, such as a whistle or bird chirp, whereas a lower "
            "frequency produces a deeper sound like a drum. Amplitude measures the maximum displacement "
            "of a vibration from its rest position; a larger amplitude produces a louder sound measured "
            "in decibels. Human ears can normally hear audible sounds between 20 hertz and 20,000 hertz. "
            "Unwanted, excessively loud sounds cause noise pollution, which can disturb sleep, raise "
            "blood pressure, and damage hearing over time. Planting trees helps absorb unwanted noise."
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
    """Persist the textbook corpus (JSON + plain text) and 50-question eval set."""
    data_dir = (base_dir or Path(__file__).resolve().parent.parent) / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "science_corpus.json").write_text(
        json.dumps(CORPUS, indent=2), encoding="utf-8"
    )
    (data_dir / "eval_50_questions.json").write_text(
        json.dumps(EVAL_QUESTIONS, indent=2), encoding="utf-8"
    )
    lines: List[str] = []
    for p in CORPUS:
        lines.append(str(p["text"]))
    for q in EVAL_QUESTIONS:
        lines.append(f"Question: {q['question']}")
    (data_dir / "science_corpus.txt").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    save_datasets()
    total_chars = sum(len(str(p["text"])) for p in CORPUS)
    print(f"Saved {len(CORPUS)} passages ({total_chars} chars) and {len(EVAL_QUESTIONS)} eval questions.")
