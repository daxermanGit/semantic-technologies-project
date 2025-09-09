#!/usr/bin/env python3
"""
Simple test runner to verify ontology correctness
"""

import os
import sys
from pathlib import Path

def check_file_exists(file_path, description):
    """Check if a file exists and return result"""
    exists = Path(file_path).exists()
    status = "✅ PASS" if exists else "❌ FAIL"
    print(f"  {status}: {description}")
    return exists

def check_content_exists(file_path, content, description):
    """Check if content exists in file"""
    try:
        if Path(file_path).exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                file_content = f.read()
            exists = content in file_content
            status = "✅ PASS" if exists else "❌ FAIL"
            print(f"  {status}: {description}")
            return exists
        else:
            print(f"  ❌ FAIL: {description} (file not found)")
            return False
    except Exception as e:
        print(f"  ❌ FAIL: {description} (error: {str(e)})")
        return False

def main():
    project_root = Path(os.getcwd())
    print("🧪 ONTOLOGY VALIDATION TESTS")
    print("=" * 50)
    
    total_tests = 0
    passed_tests = 0
    
    # Exercise 5 Tests
    print("\n📋 EXERCISE 5 - Semantic Web Services")
    print("-" * 40)
    
    e5_tests = [
        (project_root / "E5" / "solution.owl", "E5 solution.owl exists"),
        ("fto:hasPostcondition", project_root / "E5" / "solution.owl", "E5 hasPostcondition property"),
        ("fto:isCheckedBy", project_root / "E5" / "solution.owl", "E5 isCheckedBy property"),
        ("Postcondition_HBW_1_Status_Of_Light_Barrier_3_Interrupted_True", project_root / "E5" / "solution.owl", "E5 postcondition individual")
    ]
    
    for test in e5_tests:
        if len(test) == 2:
            result = check_file_exists(test[0], test[1])
        else:
            result = check_content_exists(test[1], test[0], test[2])
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Exercise 6 Tests
    print("\n📋 EXERCISE 6 - Service Executions")
    print("-" * 40)
    
    e6_files = [
        "model_with_data.owl", "concept_sketch.pdf", "cellfie_rules_pressure.json",
        "cellfie_rules_acc.json", "cellfie_rules_lb.json", "cellfie.log",
        "VGR1_pressure.xlsx", "VGR1_BMX055_Acceleration.xlsx", "HBW_WaitingPlatform_LB.xlsx"
    ]
    
    for file_name in e6_files:
        result = check_file_exists(project_root / "E6" / file_name, f"E6 {file_name}")
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Check E6 content
    e6_content_tests = [
        ("Service_Execution_VGR_1_1", project_root / "E6" / "model_with_data.owl", "E6 service execution 1"),
        ("2024-07-03T11:01:03", project_root / "E6" / "model_with_data.owl", "E6 correct timestamps"),
        ("fto:hasStartTime", project_root / "E6" / "model_with_data.owl", "E6 hasStartTime property"),
        ("fto:executesService", project_root / "E6" / "model_with_data.owl", "E6 executesService property"),
        ("sosa:hasSimpleResult", project_root / "E6" / "model_with_data.owl", "E6 SOSA properties")
    ]
    
    for test in e6_content_tests:
        result = check_content_exists(test[1], test[0], test[2])
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Exercise 7 Tests
    print("\n📋 EXERCISE 7 - SPARQL Query")
    print("-" * 40)
    
    e7_tests = [
        (project_root / "E7" / "query.txt", "E7 query.txt exists"),
        (project_root / "E7" / "model_inferred.owl", "E7 model_inferred.owl exists"),
        ("?startTime", project_root / "E7" / "query.txt", "E7 SPARQL startTime variable"),
        ("?endTime", project_root / "E7" / "query.txt", "E7 SPARQL endTime variable"),
        ("FILTER NOT EXISTS", project_root / "E7" / "query.txt", "E7 SPARQL failure logic")
    ]
    
    for test in e7_tests:
        if len(test) == 2:
            result = check_file_exists(test[0], test[1])
        else:
            result = check_content_exists(test[1], test[0], test[2])
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Exercise 8 Tests
    print("\n📋 EXERCISE 8 - Reasoning")
    print("-" * 40)
    
    e8_tests = [
        (project_root / "E8" / "model_failure_modes.owl", "E8 model_failure_modes.owl exists"),
        (project_root / "E8" / "reasoning_explanation.txt", "E8 reasoning_explanation.txt exists"),
        ("Successful", project_root / "E8" / "model_failure_modes.owl", "E8 Successful failure mode"),
        ("Leakage", project_root / "E8" / "model_failure_modes.owl", "E8 Leakage failure mode"),
        ("Blocked", project_root / "E8" / "model_failure_modes.owl", "E8 Blocked failure mode"),
        ("owl:equivalentClass", project_root / "E8" / "model_failure_modes.owl", "E8 OWL restrictions")
    ]
    
    for test in e8_tests:
        if len(test) == 2:
            result = check_file_exists(test[0], test[1])
        else:
            result = check_content_exists(test[1], test[0], test[2])
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Exercise 9 Tests
    print("\n📋 EXERCISE 9 - Multi-format Modeling")
    print("-" * 40)
    
    e9_files = [
        "SemTech_OWL_modified.owl", "SemTech_TTL_modified.ttl", "reflection.txt"
    ]
    
    for file_name in e9_files:
        result = check_file_exists(project_root / "E9" / file_name, f"E9 {file_name}")
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Check JSOnto files
    jsonto_files = [
        "SemTech.json", "classes.json", "objectProperties.json",
        "dataProperties.json", "annotationProperties.json", "individuals.json"
    ]
    
    for file_name in jsonto_files:
        result = check_file_exists(project_root / "E9" / "JSOnto" / file_name, f"E9 JSOnto {file_name}")
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Check E9 content
    e9_content_tests = [
        ("University", project_root / "E9" / "SemTech_OWL_modified.owl", "E9 University class"),
        ("Student", project_root / "E9" / "SemTech_TTL_modified.ttl", "E9 Student class"),
        ("LectureHall", project_root / "E9" / "JSOnto" / "classes.json", "E9 LectureHall class"),
        ("david_castro", project_root / "E9" / "SemTech_TTL_modified.ttl", "E9 david_castro individual"),
        ("hs_13", project_root / "E9" / "JSOnto" / "individuals.json", "E9 hs_13 individual")
    ]
    
    for test in e9_content_tests:
        result = check_content_exists(test[1], test[0], test[2])
        total_tests += 1
        if result:
            passed_tests += 1
    
    # Final Results
    print("\n" + "=" * 50)
    print("📊 FINAL TEST RESULTS")
    print("=" * 50)
    
    percentage = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    print(f"\n🎯 OVERALL SCORE: {passed_tests}/{total_tests} ({percentage:.1f}%)")
    
    if percentage >= 95:
        print("\n🏆 EXCELLENT: Project is ready for submission!")
    elif percentage >= 85:
        print("\n👍 GOOD: Minor issues to address")
    elif percentage >= 70:
        print("\n⚠️  NEEDS WORK: Several issues to fix")
    else:
        print("\n❌ MAJOR ISSUES: Significant problems detected")
    
    return percentage >= 85

if __name__ == "__main__":
    main()
