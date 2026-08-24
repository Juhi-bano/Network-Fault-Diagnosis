import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------------
# 1. Load Dataset
# -----------------------------------

df = pd.read_csv("cases.csv")


# -----------------------------------
# 2. Combine important text columns
# -----------------------------------

df["combined_text"] = (
    df["symptom"].fillna("") + " " +
    df["topology_note"].fillna("") + " " +
    df["show_outputs"].fillna("")
)


# -----------------------------------
# 3. TF-IDF
# -----------------------------------

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english"
)

case_vectors = vectorizer.fit_transform(df["combined_text"])


# -----------------------------------
# 4. Networking concepts
# -----------------------------------

networking_concepts = [
    "DNS",
    "DHCP",
    "OSPF",
    "ACL",
    "VLAN",
    "NAT",
    "HSRP",
    "VTP",
    "CDP",
    "IPv6",
    "DAI",
    "Port Security",
    "Static Routing",
    "Inter-VLAN Routing",
    "VLAN Trunking",
    "Switching",
    "Addressing",
    "Subnetting",
    "Wireless"
]

def get_recommendation(fault, concept):

    recommendations = {

        "DNS": [
            "Check the DNS server configuration.",
            "Verify that the DNS service is enabled.",
            "Test DNS resolution using nslookup."
        ],

        "DHCP": [
            "Check the DHCP server and scope configuration.",
            "Verify that the DHCP pool has available addresses.",
            "Check DHCP relay or IP helper configuration."
        ],

        "OSPF": [
            "Verify the OSPF configuration on both routers.",
            "Check Hello and Dead timer values.",
            "Verify that the interfaces are in the correct OSPF area."
        ],

        "ACL": [
            "Check the ACL rules applied to the interface.",
            "Verify that the required traffic is permitted.",
            "Check the direction in which the ACL is applied."
        ],

        "VLAN": [
            "Verify the VLAN configuration on the switch.",
            "Check the access VLAN assigned to the port.",
            "Verify trunk configuration between switches."
        ],

        "VLAN Trunking": [
            "Check whether the interfaces are configured as trunks.",
            "Verify allowed VLANs on the trunk.",
            "Check native VLAN configuration."
        ],

        "NAT": [
            "Verify the NAT configuration.",
            "Check inside and outside interface configuration.",
            "Verify the NAT/PAT rules."
        ],

        "HSRP": [
            "Verify HSRP configuration on both devices.",
            "Check HSRP timers and priorities.",
            "Verify that both devices are in the same HSRP group."
        ],

        "Port Security": [
            "Check the port-security configuration.",
            "Verify the allowed MAC addresses.",
            "Check whether the security violation limit was exceeded."
        ],

        "Static Routing": [
            "Check the static route configuration.",
            "Verify the next-hop IP address.",
            "Use the routing table to confirm the route."
        ]
    }

    return recommendations.get(
        concept,
        [
            "Check the device configuration.",
            "Verify interface status and connectivity.",
            "Review the relevant network configuration."
        ]
    )
# -----------------------------------
# 5. Diagnosis Function
# -----------------------------------

def diagnose(user_input):

    # Convert user input to lowercase
    user_text = user_input.lower()

    # Convert user input into TF-IDF vector
    user_vector = vectorizer.transform([user_input])

    # Calculate TF-IDF similarity
    similarities = cosine_similarity(
        user_vector,
        case_vectors
    )[0]

    # Copy similarity scores
    final_scores = similarities.copy()


    # -----------------------------------
    # Give extra importance to concepts
    # -----------------------------------

    for i, concept in enumerate(df["concept_tag"]):

        if concept.lower() in user_text:

            final_scores[i] += 0.25


    # -----------------------------------
    # Find best matching case
    # -----------------------------------

    best_index = final_scores.argmax()

    best_case = df.iloc[best_index]


    # -----------------------------------
    # Return diagnosis
    # -----------------------------------

    recommendation = get_recommendation(
    best_case["expected_fault"],
    best_case["concept_tag"]
    )

    return {
    "case_id": best_case["case_id"],
    "fault": best_case["expected_fault"],
    "osi_layer": best_case["osi_layer"],
    "concept": best_case["concept_tag"],
    "severity": best_case["severity"],

    "similarity": similarities[best_index],
    "final_score": final_scores[best_index],

    "recommendation": recommendation,

    "symptom": best_case["symptom"],
    "topology": best_case["topology_note"],
    "show_outputs": best_case["show_outputs"]
}


# -----------------------------------
# 6. Test the system
# -----------------------------------

if __name__ == "__main__":

    user_problem = input(
        "Enter your network problem: "
    )

    result = diagnose(user_problem)

    print("\n===== Network Diagnosis =====")

    print(
        "Case ID       :",
        result["case_id"]
    )

    print(
        "Possible Fault:",
        result["fault"]
    )

    print(
        "OSI Layer     :",
        result["osi_layer"]
    )

    print(
        "Concept       :",
        result["concept"]
    )

    print(
        "Severity      :",
        result["severity"]
    )

    print(
        "TF-IDF Similarity:",
        round(
            result["similarity"] * 100,
            2
        ),
        "%"
    )

    print(
        "Final Score   :",
        round(
            result["final_score"] * 100,
            2
        ),
        "%"
    )

    print("\nRecommended Troubleshooting Steps:")
    for step in result["recommendation"]:
        print("-", step)