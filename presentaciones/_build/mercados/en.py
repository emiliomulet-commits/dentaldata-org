LANG = "en"
UI = {
 "rm": "Reduced motion: each scene is shown complete.", "ini": "Press → or the space bar to start",
 "locucion": "🔊 Voice-over on", "ctl": "Presentation controls", "ant": "Previous scene", "pp": "Play or pause",
 "sig": "Next scene", "pista": "← → space · 1–{n} · F · H hides", "pc": "Full screen",
 "escena": "Scene", "quitar": "🔇 Sound off", "activar": "🔊 Sound on", "ver": "▶ Watch with voice-over (sound on)",
}
PIEZAS = {
"p01": ([
 "Why are dental data missing from the European Health Data Space?",
 "Why are dental data missing from the EHDS?",
 "Animated presentation by Dental Data: why dentistry is the great absentee of the European Health Data Space (EHDS).",
 "Sources: comparative study by Software in a Box covering eight countries (Nov. 2026) · Regulation (EU) 2025/327",
 "Opening", "Dental Data · Question 1", "Why are dental data missing from the", "European Health Data Space", "?",
 "The great absentees", "European Health Data Space (EHDS)", "Dental data are", "the great absentees",
 "Patient summary", "ePrescription", "Medical images", "Laboratory results", "Dentistry", "not connected",
 "Why", "Not for lack of value, but because of", "how dentistry", "is organised",
 "Small practices", "Most are micro-businesses", "Private or mixed funding", "Families and insurers pay most",
 "Proprietary software", "Each practice has its own", "No registries", "No dental registries for adults",
 "Europe in figures", "Europe", "One product, eight countries, two business models",
 "8", "&lt;small&gt; countries&lt;/small&gt;", "eight", "0", "studied", "European dental systems studied in our report",
 "2", ".", "&lt;small&gt;&lt;/small&gt;", "two", "0", "models", "funding models: social insurance and private dentistry",
 "0", ".", "none", "0", "designated", "health data access bodies formally designated (Nov. 2026)",
 "Data islands", "The data exist, but they live", "on islands", "stay", "No connection between practices",
 "no registry", "No registry for adults and no link to national records",
 "Closing", "The data exist.", "Nobody connects them.", "Dental Data connects them", "without moving them", ".",
], """Dental data are the great absentees of the European Health Data Space. Not for lack of value, but because of how dentistry is
 organised. Across Europe, most practices are small businesses with their own software. In some countries public insurance pays for
 dental care; in others, families and private insurers pay almost everything. We studied eight countries and found two funding models,
 and none of them has yet formally designated its health data access body. In nearly all of them, clinical dental data stay in each
 practice, with no registry for adults and no link to national health records. The data exist, they are abundant, and their owners have
 reasons to share them under control. What is missing is someone to connect them. That is Dental Data.""",
 ["Dental data are the", "Not for lack", "We studied eight", "In nearly all", "The data exist, they"]),

"p02": ([
 "How does a federated data space work?", "How does a federated data space work?",
 "Animated presentation by Dental Data: how a federated dental data space works.",
 "Source: Dental Data · the solution and its use cases (public knowledge base)",
 "Opening", "Dental Data · Question 2", "How does a", "federated", "data space work?",
 "The practice", "Each participant keeps its records", "in its own software", "next to", "Practice software", "records and X-rays",
 "installed", "Connector", "installed next to it",
 "The network", "The connectors form a network with a", "common catalogue", "Common catalogue", "metadata only",
 "Practice", "+ connector", "Practice", "+ connector", "Dental chain", "+ connector", "Insurer or payer", "+ connector",
 "The catalogue says which data exist. It does not store them.",
 "A question", "The question travels;", "only the result comes back", "Common catalogue", "metadata only",
 "Practice", "+ connector", "Practice", "+ connector", "Dental chain", "+ connector", "Insurer or payer", "+ connector",
 "1 · The question travels", "2 · Computed in each practice", "3 · The aggregated result comes back",
 "What travels and what does not", "What moves over the network…", "and what does not", "Travels", "Consents", "Catalogue metadata",
 "Aggregated results", "Does not travel", "Identifiable records", "X-rays",
 "Closing", "The data stay.", "The answer travels.", "That is how a federated data space works.",
], """In a federated data space, each practice, chain, insurer or payer keeps its records in its own practice management software.
 A connector is installed next to that software. The connector publishes in a common catalogue which data exist, but not the data
 themselves. When someone needs an indicator, the question travels to each practice, is computed there, and only the aggregated result
 comes back. Consents, metadata and results move over the network. Never an identifiable record. The data stay in the practice. What
 travels is the answer.""",
 ["In a federated", "The connector publishes", "When someone", "Consents, metadata", "The data stay"]),

"p03": ([
 "Do my data leave the practice?", "Do my data leave the practice?",
 "Animated presentation by Dental Data: privacy, usage contracts and the practice's control over its data.",
 "Sources: Dental Data (knowledge base) · GDPR · Regulation (EU) 2025/327, Art. 54 and 71 · General information; not legal advice",
 "Opening", "Dental Data · Question 3", "Do my data leave", "the practice", "?",
 "The answer", "No.", "No identifiable record", "leaves the practice",
 "The contract", "Every use of the data has", "a digital contract", "Usage contract (ODRL)",
 "who accesses", "Who accesses?", "for what", "For what?", "for how long", "For how long?",
 "that contract", "And it does not stay on paper:", "the machine", "the machine", "enforces it",
 "The machine enforces it", "No contract, no access.", "With a contract, only an aggregated result.",
 "has one", "Request", "without a contract", "has one", "Request", "with a contract", "Practice", "with its connector",
 "no access", "Access denied", "only an", "aggregated", "Aggregated result",
 "The framework", "The practice always decides,", "within the law", "General Data Protection Regulation", "GDPR", "national",
 "National data protection law in each country", "authority", "Data protection authority",
 "never used", "EHDS · Art. 54: never for advertising", "advertising",
 "EHDS · Art. 71: the patient can opt out",
 "Closing", "No contract,", "no access.", "The practice always decides.",
], """Do the data leave the practice? No. No identifiable record leaves the practice. Every use of the data is governed by a digital
 contract that defines who accesses, for what and for how long. And that contract does not stay on paper: the machine enforces it
 itself. If a request has no contract, there is no access. If it has one, only an aggregated result comes back. The practice always
 decides, within the framework of the General Data Protection Regulation and national law in each country, under the supervision of its
 data protection authority. And with a clear rule of the European Health Data Space: health data are never used for advertising.""",
 ["Do the data leave", "Every use", "If a request", "The practice always", "FIN"]),

"p04": ([
 "What does a dental chain gain?", "What does a dental chain gain?",
 "Animated presentation by Dental Data: comparable quality indicators across practices without migrating records.",
 "Sources: Dental Data · use cases and pilot (knowledge base) · Regulation (EU) 2025/327, Art. 72 · Illustrative bars",
 "Opening", "Dental Data · Question 4", "What does a", "dental chain", "gain?",
 "The problem", "A chain grows by acquiring practices…", "and each practice has its own software",
 "Practice 1", "Software A", "Practice 2", "Software B", "Practice 3", "Software C", "Practice 4", "Software D", "Practice 5", "Software E",
 "migrating", "Comparing today means migrating records: costly and risky",
 "No migration", "With Dental Data there is no need:", "a connector next to each software",
 "Practice 1", "Software A", "Connector", "Practice 2", "Software B", "Connector", "Practice 3", "Software C", "Connector",
 "Practice 4", "Software D", "Connector", "Practice 5", "Software E", "Connector",
 "Comparable indicators", "The same indicator,", "computed in each practice",
 "Practice 1", "Practice 2", "Practice 3", "Practice 4", "Practice 5",
 "The same definition, based on clinical guidelines", "moving", "Not a single record moves",
 "Added value", "And on top of that…", "Demonstrable quality", "To regulators, payers and insurers in each country.",
 "ready", "Ready for the EHDS", "And for each country's health data access body.",
 "Closing", "Demonstrable quality,", "without migrating a single record.", "Comparable quality indicators across the whole network.",
], """A dental chain grows by acquiring practices, and each practice comes with its own software. Across Europe, chains and groups
 are consolidating fast. Comparing quality today means migrating records, a costly and risky process. With Dental Data there is no
 need. A connector is installed next to each software, and the indicators are computed in each practice with the same definition,
 based on clinical guidelines. Management sees comparable results for the whole network, without a single record moving. And the
 chain can demonstrate its quality to regulators, payers and insurers, ready for the European Health Data Space. Demonstrable quality,
 without migrating a single record.""",
 ["A dental chain grows", "With Dental Data", "Management sees", "And the chain", "Demonstrable quality, without"]),

"p05": ([
 "What does an insurer or payer gain?", "What does an insurer or payer gain?",
 "Animated presentation by Dental Data: consistent data on the costs and outcomes of a dental network without centralising records.",
 "Sources: Dental Data (knowledge base) · Regulation (EU) 2025/327, Art. 54",
 "Opening", "Dental Data · Question 5", "What does an", "insurer or payer", "gain?",
 "The network", "Contracted practices,", "each with its own software",
 "Insurer or payer", "Public cover", "where it exists", "Private cover", "insurers and mutuals", "Contracted practice", "own software",
 "Contracted practice", "own software", "Costs and outcomes scattered",
 "Consistent data", "Consistent data from the whole network,", "without centralising records",
 "Insurer or payer", "Practice", "own software", "Practice", "own software", "Practice", "own software", "Practice", "own software",
 "Computed in each practice · the aggregated result comes back",
 "A channel", "Also for", "public programmes", "Public dental programmes", "Pilots and reforms", "measure outcomes", "Dental data space",
 "Clear limits", "With clear limits:", "what the EHDS prohibits", "advertising", "Advertising",
 "Health data are never used for advertising.", "decisions", "Detrimental decisions",
 "Nor for decisions that harm people, including in insurance.", "Regulation (EU) 2025/327, Article 54",
 "Closing", "Consistent data from the whole network,", "without centralising records.", "With control always in the practice.",
], """An insurer, a mutual or a public payer works with hundreds of practices, each with its own software, and cannot compare their
 results. Dental Data gives it consistent data from the whole network without centralising records: the computation happens in each
 practice and only the aggregated result comes back. The same applies to public dental programmes and reforms, which will have to
 measure their outcomes. With clear limits: the European Health Data Space prohibits using these data for advertising or for decisions
 that harm people, including in insurance. Consistent data from the whole network, without centralising records.""",
 ["An insurer, a mutual", "Dental Data gives", "The same applies", "With clear limits", "Consistent data from the whole network, without"]),

"p06": ([
 "AI on X-rays without moving the X-rays", "How does AI on dental X-rays work?",
 "Animated presentation by Dental Data: federated learning and confidential computing on dental images.",
 "Sources: Dental Data (knowledge base) · Regulation (EU) 2026/1744 · Regulation (EU) 2025/327 · Model in clinical validation; it does not replace the professional's diagnosis · Supervision: national medical device authorities and AI Act authorities",
 "Opening", "Dental Data · Question 6", "How do you train a", "dental AI", "without moving the X-rays?",
 "The dilemma", "Training AI requires many X-rays…", "pooling them is a risk", "One central store",
 "Centralising X-rays increases the risk",
 "The algorithm travels", "Dental Data reverses the path:", "the algorithm travels", "AI model",
 "Practice", "the X-rays stay", "Practice", "the X-rays stay", "Practice", "the X-rays stay",
 "learns", "Learns in each practice", "returns", "Returns only what it learned",
 "Confidential computing", "Confidential", "computing", "Protects the data even while they are processed.",
 "The model", "First model", "Interproximal caries", "On dental X-rays.", "bone loss", "Periodontal bone loss",
 "On dental X-rays.", "validation", "In clinical validation", "aid", "An aid for the professional: it does not replace the diagnosis",
 "What comes next", "Ready for", "what comes next", "2 Aug 2028", "AI Act: obligations for AI in medical devices",
 "two thousand thirty-one", "26 Mar 2031", "Medical images enter the European Health Data Space",
 "Closing", "The algorithm", "goes to the data.", "AI on dental images without moving X-rays.",
], """Training a dental AI requires many X-rays. But pooling them in one place is a risk. Dental Data reverses the path: the
 algorithm travels to each practice, learns there and returns only what it learned, never the images. The computations use confidential
 computing, which protects the data while they are being processed. The first model, for interproximal caries and periodontal bone
 loss, is in clinical validation. It is an aid for the professional: it does not replace their diagnosis. And it is getting ready for
 what comes next: in two thousand thirty-one, medical images enter the European Health Data Space. The algorithm goes to the data.""",
 ["Training a dental", "Dental Data reverses", "The computations", "The first model", "And it is getting", "The algorithm goes"]),

"p07": ([
 "Which dates does the European Health Data Space set?", "Which dates does the EHDS set?",
 "Animated presentation by Dental Data: the EHDS calendar and the status of the health data access bodies in Europe.",
 "Sources: Regulation (EU) 2025/327 (Art. 50 and 105) · Software in a Box comparative study (Nov. 2026)",
 "Opening", "Dental Data · Question 7", "Which dates does the", "European Health Data Space", "set?",
 "Timeline", "Already in force", "and with dates", "26 Mar 2025", "In force", "two thousand twenty-seven", "26 Mar 2027",
 "Access bodies designated", "two thousand twenty-nine", "26 Mar 2029", "Secondary use: most of the rules apply",
 "two thousand thirty-one", "26 Mar 2031", "Medical images, such as X-rays",
 "The window", "Between 2027 and 2029:", "two years to connect practices and chains",
 "26 Mar 2025", "In force", "26 Mar 2027", "Access bodies designated", "26 Mar 2029", "Secondary use: most of the rules apply",
 "26 Mar 2031", "Medical images, such as X-rays",
 "Article 50", "Most practices are micro-businesses:", "exempt by default", "take part", "through",
 "Independent practices", "Art. 50: exempt unless the State decides otherwise", "aggregated channel", "Aggregated channel",
 "chains · associations · insurers and payers", "through", "Dental data space",
 "Europe", "Europe", "Access bodies: status by country", "member state",
 "Draft laws in some countries, candidate agencies in others, preparation elsewhere. No Member State had formally designated its access body by November 2026.",
 "designated", "Status as of November 2026",
 "Closing", "Whoever is connected by 2029", "will be the natural partner", "of the health data access bodies.",
], """The European Health Data Space is already in force and has dates. By March two thousand twenty-seven, each country must
 designate its access bodies. In March two thousand twenty-nine, most of the rules on secondary use apply, and in two thousand
 thirty-one medical images arrive, such as dental X-rays. Most practices are micro-businesses and are exempt by default: to take part
 they need an aggregated channel, through chains, associations or insurers. Each Member State is preparing its access body: some have a
 draft law, others a candidate agency. None had been formally designated by November two thousand twenty-six. Whoever arrives connected
 will be the natural partner.""",
 ["The European Health", "In March two thousand twenty-nine", "Most practices", "Each Member State", "Whoever arrives"]),

"p08": ([
 "What technology is behind Dental Data?", "What technology is behind Dental Data?",
 "Animated presentation by Dental Data: Microsoft inside the node, open European standards at the borders.",
 "Sources: Dental Data · technology and company (knowledge base) · Microsoft and Azure are trademarks of Microsoft Corporation; cited as text",
 "Opening", "Dental Data · Question 8", "What technology is behind", "Dental Data", "?",
 "The rule", "One simple rule", "Microsoft", "Azure", "data in the EU", "Inside the node", "At the border: open standards",
 "Inside the node", "Inside the node:", "Microsoft", "Connector on Microsoft Azure", "With the data in the European Union.",
 "integrated", "Integrated", "With the practice management software.", "deployed", "Deployed by partners", "Integrators and Azure partners.",
 "At the border", "At the borders:", "open European standards", "gaiax", "Gaia-X", "protocol", "IDSA", "eclipse", "Dataspace Protocol",
 "eclipse edc", "Eclipse EDC", "verifiable", "Verifiable credentials", "fhir", "FHIR", "dicom", "DICOM", "healthdcatap", "HealthDCAT-AP",
 "Open to everyone", "Anyone can connect,", "even without Microsoft", "Node on Azure", "Participant without Microsoft",
 "Open standards", "Connects the same way",
 "Experience", "We are not starting from scratch:", "three real data spaces", "Global Data Care", "Health, on Gaia-X and Pontus-X.",
 "PROCUREDATA", "Public procurement.", "EcoDataNet", "Waste and circular economy.",
 "Demonstrators funded by SEDIA (2024–2026), with our own Eclipse-based connectors.",
 "Closing", "Microsoft inside the node.", "Open standards at the borders.", "A dental data space open to everyone.",
], """Dental Data follows a simple rule: Microsoft inside the node, open standards at the borders. Inside each node, the connector
 runs on Microsoft Azure, with the data in the European Union, integrated with the practice management software and deployed by Azure
 partners. At the borders, the space speaks open European standards: Gaia-X, the dataspace protocol, Eclipse EDC, verifiable
 credentials, FHIR, DICOM and HealthDCAT-AP. So any participant can connect, even without Microsoft. And we are not starting from
 scratch: Software in a Box has already designed and run three real data spaces. In France, the node is also available on a certified
 sovereign provider.""",
 ["follows a simple", "Inside each", "At the borders, the space", "So any participant", "And we are not", "FIN"]),

"p09": ([
 "What does Dental Data offer the industry?", "What does Dental Data offer the industry?",
 "Animated presentation by Dental Data: real-world evidence under contract for manufacturers, AI companies and practice software vendors.",
 "Sources: Dental Data (knowledge base) · Regulation (EU) 2025/327, Art. 54",
 "Opening", "Dental Data · Question 9", "What does Dental Data offer the", "industry", "?",
 "Who", "For those who need to know", "what happens in the practice", "Implants", "materials", "Materials", "artificial", "Artificial intelligence",
 "need", "Practice software",
 "Real-world evidence", "Real-world evidence,", "without identifiable data", "Industry", "question under contract",
 "Practices", "Practices", "Practices", "Aggregated results come back, never records",
 "For practice software", "For practice software:", "a connector that adds services", "Your practice software",
 "Integrated connector", "New services", "for your customers",
 "The rules", "The rules", "do not change", "A contract for each use", "Who, for what and for how long.", "only aggregated",
 "Aggregated only", "No identifiable data leave the practice.", "never", "Never advertising", "The EHDS prohibits it (Art. 54).",
 "Closing", "Real evidence,", "organised and under contract.", "For the industry and dental software.",
], """For the dental industry, real-world evidence is worth a lot. Manufacturers of implants and materials, and artificial
 intelligence companies, need to know how their products perform in the practice. Dental Data offers them that evidence, organised and
 under contract: questions answered in the practices and aggregated results that come back without identifiable data. For practice
 software vendors, the connector is a component that integrates with their product and opens new services for their customers. The
 rules do not change: a contract for each use, only aggregated results and never advertising. Real evidence, organised and under
 contract.""",
 ["For the dental industry", "Dental Data offers", "For practice software", "The rules do not", "Real evidence, organised"]),

"p10": ([
 "How do you join Dental Data?", "How do you join Dental Data?",
 "Animated presentation by Dental Data: the partner programme in Europe, the roadmap and how to join.",
 "Sources: Dental Data · partner programme and roadmap (knowledge base) · No published prices",
 "Opening", "Dental Data · Question 10", "How do you join", "Dental Data", "?",
 "We are looking for", "We are looking for", "Technology, software and industry partners across Europe", "Chains and insurers ready to start in their own country",
 "country", "Country pages explain each market",
 "Funding", "Your own use case", "funds the connector", "Costs are shared between countries; the amount depends on the number of practices and is set in a conversation.",
 "Roadmap", "The", "roadmap", "2027", "First pilots", "connect", "2027–2029",
 "Connect the first practices", "catalogued", "Mar 2029", "Catalogued data space for the EHDS",
 "then", "2029–2031", "Dental imaging line",
 "We also want to talk to", "We also want to talk to…", "Dental software vendors", "industry", "Dental industry",
 "projects", "EU projects", "research", "Research", "associations", "Professional associations",
 "Shall we talk?", "Shall we talk?", "partners@softwareinabox.eu", "+34 601 398 868", "www.dentaldata.org",
], """We are looking for technology partners, dental software vendors and industry partners across Europe, and for chains and
 insurers ready to start in their own country. Our country pages explain what we are looking for in each market. Your own use case
 funds the connector, and countries share the costs. Between two thousand twenty-seven and two thousand twenty-nine we will connect the
 first practices; in two thousand twenty-nine, a catalogued dental data space ready for the European Health Data Space; then, dental
 imaging. We also want to talk to the dental industry, EU projects, research and professional associations. Shall we talk? Write to
 partners at softwareinabox dot eu.""",
 ["We are looking", "Your own use case", "Between two thousand", "We also want", "Shall we talk?"]),

"p11": ([
 "What do we build on Microsoft Azure?", "What do we build on Microsoft Azure?",
 "Animated presentation by Dental Data: the architecture of the dental data space with Microsoft Azure components and the Eclipse EDC connector.",
 "Sources: Dental Data · technical document (v1.3) and MVP proposal (v1.4) · Official Microsoft icons (Azure, Microsoft Entra and Microsoft Fabric), used under their terms for architecture diagrams · Microsoft, Azure, Entra, Fabric and their service names are trademarks of Microsoft Corporation",
 "Opening", "Dental Data · Question 11", "What do we build on", "Microsoft Azure", "?",
 "The rule", "One rule guides the design", "Border · open standards", "Node · Microsoft Azure", "Microsoft", "inside the node",
 "Open standards at the border",
 "The practice", "1 · In the", "practice", "X-ray unit", "X-ray, CBCT", "DICOM gateway", "DICOM gateway", "Orthanc · open source",
 "pseudonymised", "Pseudonymised at source", "without data that identify the patient",
 "The data node", "2 · The", "data node", "on Azure", "Data node · Microsoft Azure", "azure health", "Azure Health Data Services",
 "the record", "Record · FHIR", "the image", "Image · DICOM", "microsoft fabric", "Microsoft Fabric", "prepares the analysis",
 "onelake", "OneLake", "open formats",
 "Security", "3 · A layer of", "security and identity", "Security and identity · around everything",
 "entra id", "Microsoft Entra ID", "identities", "key vault", "Azure Key Vault", "keys and secrets", "defender",
 "Microsoft Defender for Cloud", "protection", "sentinel", "Microsoft Sentinel", "monitoring",
 "The border", "4 · The", "border", ": the Eclipse EDC connector", "Border · open standards", "azure kubernetes", "Azure Kubernetes Service",
 "where it runs", "Eclipse", "Eclipse EDC connector", "open source", "publishes", "Catalogue", "HealthDCAT-AP",
 "negotiates", "Contract", "ODRL", "identifies", "Credentials", "Gaia-X",
 "The AI", "5 · The", "AI", ": the model travels, the data do not", "azure machine", "Azure Machine Learning",
 "federated learning · NVIDIA FLARE", "Practice A", "Practice B", "Practice C", "the model travels", "the model travels", "the model travels",
 "confidential computing", "Confidential computing", "protects data while they are processed", "microsoft foundry", "Microsoft Foundry",
 "drafts the dentist reviews",
 "The path", "The path of an X-ray", "Practice", "DICOM gateway", "Azure Health Data Services", "Microsoft Fabric and OneLake",
 "Eclipse EDC", "on Azure Kubernetes Service", "European network", "other practices", "Security and identity",
 "Microsoft Entra ID · Azure Key Vault · Microsoft Defender for Cloud · Microsoft Sentinel", "identifiable data",
 "No identifiable data leave the node",
 "Closing", "Microsoft inside the node.", "Open standards at the border.", "That is how we build Dental Data on Microsoft Azure.",
], """This is what we build on Microsoft Azure for Dental Data. One rule guides the design: Microsoft inside the node, open standards
 at the border. In the practice, the X-ray leaves the unit through an open source DICOM gateway, Orthanc, and is pseudonymised at
 source. In the data node, Azure Health Data Services stores the record in FHIR and the image in DICOM. Microsoft Fabric and OneLake
 prepare the data for analysis. Security comes from Microsoft Entra ID, Azure Key Vault, Microsoft Defender for Cloud and Microsoft
 Sentinel. At the border, the Eclipse EDC connector works, deployed on Azure Kubernetes Service. It publishes the catalogue in
 HealthDCAT-AP, negotiates ODRL contracts and identifies itself with Gaia-X credentials. The artificial intelligence is trained with
 Azure Machine Learning and federated learning: the model travels to each practice and the data stay where they are. Confidential
 computing protects the data even during processing, and Microsoft Foundry writes draft reports that the dentist reviews. So every X-ray
 follows a safe and controlled path, from the practice to the model, without any identifiable data leaving the node.""",
 ["This is what", "In the practice, the X-ray", "In the data node", "Security comes", "At the border, the Eclipse", "The artificial intelligence", "So every X-ray", "FIN"]),
}
