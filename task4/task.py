import json
import numpy as np
import ast

def calculate_membership(value, points):
    points = sorted(points, key=lambda p: p[0])

    if value <= points[0][0]:
        return points[0][1]
    if value >= points[-1][0]:
        return points[-1][1]

    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]

        if x1 <= value <= x2:
            if x2 == x1:
                return y1
            return y1 + (y2 - y1) * (value - x1) / (x2 - x1)

    return 0.0


def get_membership_value_for_term(value, membership_functions, term_id):
    for term in membership_functions:
        if term['id'] == term_id:
            return calculate_membership(value, term['points'])
    return 0.0


def normalize_term(term):
    mapping = {
        'интенсивно': 'интенсивный',
        'умеренно': 'умеренный',
        'слабо': 'слабый'
    }
    return mapping.get(term, term)


def defuzzify_center_of_gravity(output_mfs, activated_terms, num_points=1000):
    all_points = []
    for mf in output_mfs:
        for point in mf['points']:
            all_points.append(point[0])

    x_min = min(all_points)
    x_max = max(all_points)

    x_values = np.linspace(x_min, x_max, num_points)

    numerator = 0.0
    denominator = 0.0

    for x in x_values:
        max_membership = 0.0

        for term_id, activation_degree in activated_terms.items():
            membership = get_membership_value_for_term(x, output_mfs, term_id)
            clipped_membership = min(membership, activation_degree)
            max_membership = max(max_membership, clipped_membership)

        numerator += x * max_membership
        denominator += max_membership

    if denominator == 0:
        return 0.0

    return numerator / denominator


def main(temp_mf_json, control_mf_json, rules_json, current_temp):
    temp_mf_data = json.loads(temp_mf_json)
    control_mf_data = json.loads(control_mf_json)

    try:
        rules = json.loads(rules_json)
    except json.JSONDecodeError:
        rules = ast.literal_eval(rules_json)

    temp_membership_functions = temp_mf_data['температура']
    control_membership_functions = control_mf_data['температура']

    input_memberships = {}
    for term in temp_membership_functions:
        term_id = term['id']
        membership_value = calculate_membership(current_temp, term['points'])
        input_memberships[term_id] = membership_value

    activated_output_terms = {}

    for rule in rules:
        input_term = rule[0]
        output_term = normalize_term(rule[1])  

        activation_degree = input_memberships.get(input_term, 0.0)

        if output_term in activated_output_terms:
            activated_output_terms[output_term] = max(
                activated_output_terms[output_term], 
                activation_degree
            )
        else:
            activated_output_terms[output_term] = activation_degree

    result = defuzzify_center_of_gravity(
        control_membership_functions, 
        activated_output_terms
    )

    return result


if __name__ == "__main__":
    with open("D:\\Системный анализ\\system_analysis_kozlov\\task4\\parametres\\функции-принадлежности-температуры.json", "r", encoding="utf-8") as f:
        data1 = f.read()
    
    with open("D:\\Системный анализ\\system_analysis_kozlov\\task4\\parametres\\функции-принадлежности-управление.json", "r", encoding="utf-8") as f:
        data2 = f.read()
    
    with open("D:\\Системный анализ\\system_analysis_kozlov\\task4\\parametres\\функция-отображения.json", "r", encoding="utf-8") as f:
        data3 = f.read()
    
    print(main(data1, data2, data3, 10))