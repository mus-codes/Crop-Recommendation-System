# soil_mapper.py

def get_npk_from_soil(soil_type):
    """
    Converts soil type to approximate NPK and pH values.
    Input: soil_type (string)
    Output: tuple (N, P, K, pH)
    """

    # Approximate NPK values for each soil type
    soil_mapping = {
        "Alluvial": [90, 40, 40, 6.5],
        "Black":    [80, 45, 50, 7.0],
        "Red":      [60, 30, 30, 6.0],
        "Laterite": [50, 25, 25, 5.5],
        "Sandy":    [40, 20, 20, 6.0],
        "Clayey":   [70, 35, 40, 6.5]
    }

    soil_type = soil_type.strip().title()  # clean input

    if soil_type in soil_mapping:
        return soil_mapping[soil_type]  # returns [N, P, K, pH]
    else:
        # default fallback
        print("⚠️ Unknown soil type. Using default Alluvial values.")
        return soil_mapping["Alluvial"]


# Test block
if __name__ == "__main__":
    for soil in ["Alluvial", "Black", "Red", "Sandy", "Clayey", "Laterite", "Unknown"]:
        N, P, K, ph = get_npk_from_soil(soil)
        print(f"Soil: {soil} -> N:{N}, P:{P}, K:{K}, pH:{ph}")
