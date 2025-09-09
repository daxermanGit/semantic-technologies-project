#!/usr/bin/env python3
"""
Comprehensive Test Suite for Semantic Technologies Project
Tests all exercises (5-9) for correctness and functionality
"""

import os
import sys
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple, Any
import xml.etree.ElementTree as ET

class OntologyTestSuite:
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.results = {}
        self.errors = []
        
    def run_all_tests(self):
        """Run all test suites for exercises 5-9"""
        print("🧪 SEMANTIC TECHNOLOGIES PROJECT - TEST SUITE")
        print("=" * 60)
        
        # Test each exercise
        self.test_exercise_5()
        self.test_exercise_6()
        self.test_exercise_7()
        self.test_exercise_8()
        self.test_exercise_9()
        
        # Generate summary report
        self.generate_test_report()
        
    def test_exercise_5(self):
        """Test Exercise 5 - Semantic Web Services"""
        print("\n📋 TESTING EXERCISE 5 - Semantic Web Services")
        print("-" * 50)
        
        e5_path = self.project_root / "E5"
        tests = []
        
        # Test 1: Check if solution.owl exists
        solution_file = e5_path / "solution.owl"
        tests.append(("E5 solution.owl exists", solution_file.exists()))
        
        if solution_file.exists():
            try:
                # Test 2: Parse OWL file
                tree = ET.parse(solution_file)
                root = tree.getroot()
                tests.append(("E5 OWL file is valid XML", True))
                
                # Test 3: Check for postcondition individual
                content = solution_file.read_text(encoding='utf-8')
                postcondition_exists = "Postcondition_HBW_1_Status_Of_Light_Barrier_3_Interrupted_True" in content
                tests.append(("E5 Postcondition individual exists", postcondition_exists))
                
                # Test 4: Check for hasPostcondition property
                has_postcondition = "fto:hasPostcondition" in content
                tests.append(("E5 hasPostcondition property used", has_postcondition))
                
                # Test 5: Check for isCheckedBy property
                is_checked_by = "fto:isCheckedBy" in content
                tests.append(("E5 isCheckedBy property used", is_checked_by))
                
                # Test 6: Check for rdfs:label
                has_label = 'rdfs:label' in content and 'Postcondition HBW_1 LB3 Interrupted True' in content
                tests.append(("E5 rdfs:label present", has_label))
                
                # Test 7: Check for rdfs:comment
                has_comment = 'rdfs:comment' in content
                tests.append(("E5 rdfs:comment present", has_comment))
                
            except Exception as e:
                tests.append(("E5 OWL file parsing", False))
                self.errors.append(f"E5 parsing error: {str(e)}")
        
        self.results["Exercise_5"] = tests
        self._print_test_results("Exercise 5", tests)
        
    def test_exercise_6(self):
        """Test Exercise 6 - Service Executions"""
        print("\n📋 TESTING EXERCISE 6 - Service Executions")
        print("-" * 50)
        
        e6_path = self.project_root / "E6"
        tests = []
        
        # Test 1: Check required files exist
        required_files = [
            "model_with_data.owl",
            "concept_sketch.pdf", 
            "cellfie_rules_pressure.json",
            "cellfie_rules_acc.json",
            "cellfie_rules_lb.json",
            "cellfie.log",
            "VGR1_pressure.xlsx",
            "VGR1_BMX055_Acceleration.xlsx",
            "HBW_WaitingPlatform_LB.xlsx"
        ]
        
        for file_name in required_files:
            file_path = e6_path / file_name
            tests.append((f"E6 {file_name} exists", file_path.exists()))
        
        # Test OWL model content
        owl_file = e6_path / "model_with_data.owl"
        if owl_file.exists():
            try:
                content = owl_file.read_text(encoding='utf-8')
                
                # Test service executions
                execution_patterns = [
                    "Service_Execution_VGR_1_1",
                    "Service_Execution_VGR_1_2", 
                    "Service_Execution_VGR_1_3",
                    "Service_Execution_VGR_1_4",
                    "Service_Execution_VGR_1_5"
                ]
                
                for pattern in execution_patterns:
                    tests.append((f"E6 {pattern} exists", pattern in content))
                
                # Test timestamps
                timestamp_patterns = [
                    "2024-07-03T11:01:03",
                    "2024-07-03T11:01:21",
                    "2024-07-03T11:02:05",
                    "2024-07-03T11:02:27",
                    "2024-07-03T11:05:49"
                ]
                
                for timestamp in timestamp_patterns:
                    tests.append((f"E6 timestamp {timestamp}", timestamp in content))
                
                # Test SOSA properties
                sosa_properties = [
                    "sosa:madeBySensor",
                    "sosa:hasFeatureOfInterest", 
                    "sosa:hasSimpleResult",
                    "sosa:resultTime"
                ]
                
                for prop in sosa_properties:
                    tests.append((f"E6 SOSA property {prop}", prop in content))
                
                # Test custom properties
                custom_properties = [
                    "fto:hasStartTime",
                    "fto:hasEndTime",
                    "fto:executesService",
                    "fto:observedDuringExecution"
                ]
                
                for prop in custom_properties:
                    tests.append((f"E6 custom property {prop}", prop in content))
                    
            except Exception as e:
                tests.append(("E6 OWL content analysis", False))
                self.errors.append(f"E6 analysis error: {str(e)}")
        
        # Test Cellfie JSON files
        cellfie_files = ["cellfie_rules_pressure.json", "cellfie_rules_acc.json", "cellfie_rules_lb.json"]
        for cellfie_file in cellfie_files:
            file_path = e6_path / cellfie_file
            if file_path.exists():
                try:
                    with open(file_path, 'r') as f:
                        json_data = json.load(f)
                    tests.append((f"E6 {cellfie_file} valid JSON", True))
                    
                    # Check for required JSON structure
                    has_rules = "rules" in json_data
                    tests.append((f"E6 {cellfie_file} has rules", has_rules))
                    
                except Exception as e:
                    tests.append((f"E6 {cellfie_file} valid JSON", False))
                    self.errors.append(f"E6 {cellfie_file} error: {str(e)}")
        
        self.results["Exercise_6"] = tests
        self._print_test_results("Exercise 6", tests)
        
    def test_exercise_7(self):
        """Test Exercise 7 - SPARQL Query"""
        print("\n📋 TESTING EXERCISE 7 - SPARQL Query")
        print("-" * 50)
        
        e7_path = self.project_root / "E7"
        tests = []
        
        # Test required files
        required_files = ["query.txt", "model_inferred.owl"]
        for file_name in required_files:
            file_path = e7_path / file_name
            tests.append((f"E7 {file_name} exists", file_path.exists()))
        
        # Test SPARQL query content
        query_file = e7_path / "query.txt"
        if query_file.exists():
            try:
                query_content = query_file.read_text(encoding='utf-8')
                
                # Test SPARQL syntax elements
                sparql_elements = [
                    "PREFIX",
                    "SELECT",
                    "WHERE",
                    "FILTER NOT EXISTS",
                    "?exec",
                    "?startTime", 
                    "?endTime"
                ]
                
                for element in sparql_elements:
                    tests.append((f"E7 SPARQL has {element}", element in query_content))
                
                # Test specific query logic
                tests.append(("E7 Query targets LB3", "Light_Barrier_3" in query_content))
                tests.append(("E7 Query checks interrupted status", "sosa:hasSimpleResult" in query_content))
                tests.append(("E7 Query uses service executions", "fto:executesService" in query_content))
                
            except Exception as e:
                tests.append(("E7 query content analysis", False))
                self.errors.append(f"E7 query error: {str(e)}")
        
        self.results["Exercise_7"] = tests
        self._print_test_results("Exercise 7", tests)
        
    def test_exercise_8(self):
        """Test Exercise 8 - Reasoning"""
        print("\n📋 TESTING EXERCISE 8 - Reasoning")
        print("-" * 50)
        
        e8_path = self.project_root / "E8"
        tests = []
        
        # Test required files
        required_files = ["model_failure_modes.owl", "reasoning_explanation.txt"]
        for file_name in required_files:
            file_path = e8_path / file_name
            tests.append((f"E8 {file_name} exists", file_path.exists()))
        
        # Test OWL model for failure modes
        owl_file = e8_path / "model_failure_modes.owl"
        if owl_file.exists():
            try:
                content = owl_file.read_text(encoding='utf-8')
                
                # Test failure mode classes
                failure_classes = [
                    "ServiceExecution_VGR-PUT-VGR1-S2-WP_Successful",
                    "ServiceExecution_VGR-PUT-VGR1-S2-WP_FailureMode_VGR_Leakage",
                    "ServiceExecution_VGR-PUT-VGR1-S2-WP_FailureMode_VGR_Blocked"
                ]
                
                for cls in failure_classes:
                    tests.append((f"E8 class {cls.split('_')[-1]} exists", cls in content))
                
                # Test OWL restrictions
                owl_restrictions = [
                    "owl:equivalentClass",
                    "owl:Restriction",
                    "owl:onProperty",
                    "owl:someValuesFrom"
                ]
                
                for restriction in owl_restrictions:
                    tests.append((f"E8 OWL restriction {restriction}", restriction in content))
                
                # Test specific criteria
                tests.append(("E8 Pressure threshold 0.002", "0.002" in content))
                tests.append(("E8 Acceleration threshold 0.02", "0.02" in content))
                tests.append(("E8 LB3 success criteria", "= 1" in content))
                
            except Exception as e:
                tests.append(("E8 OWL analysis", False))
                self.errors.append(f"E8 OWL error: {str(e)}")
        
        self.results["Exercise_8"] = tests
        self._print_test_results("Exercise 8", tests)
        
    def test_exercise_9(self):
        """Test Exercise 9 - Multi-format Modeling"""
        print("\n📋 TESTING EXERCISE 9 - Multi-format Modeling")
        print("-" * 50)
        
        e9_path = self.project_root / "E9"
        tests = []
        
        # Test main files
        main_files = [
            "SemTech_OWL_modified.owl",
            "SemTech_TTL_modified.ttl", 
            "reflection.txt"
        ]
        
        for file_name in main_files:
            file_path = e9_path / file_name
            tests.append((f"E9 {file_name} exists", file_path.exists()))
        
        # Test JSOnto folder structure
        jsonto_path = e9_path / "JSOnto"
        tests.append(("E9 JSOnto folder exists", jsonto_path.exists()))
        
        if jsonto_path.exists():
            jsonto_files = [
                "SemTech.json",
                "classes.json",
                "objectProperties.json",
                "dataProperties.json", 
                "annotationProperties.json",
                "individuals.json"
            ]
            
            for file_name in jsonto_files:
                file_path = jsonto_path / file_name
                tests.append((f"E9 JSOnto {file_name} exists", file_path.exists()))
        
        # Test OWL content (Task 1)
        owl_file = e9_path / "SemTech_OWL_modified.owl"
        if owl_file.exists():
            try:
                content = owl_file.read_text(encoding='utf-8')
                
                # Test University concepts
                university_concepts = [
                    "University",
                    "employs",
                    "isGovernmentAffiliated",
                    "isTaughtBy",
                    "trier_university"
                ]
                
                for concept in university_concepts:
                    tests.append((f"E9 OWL {concept}", concept in content))
                    
            except Exception as e:
                tests.append(("E9 OWL analysis", False))
                self.errors.append(f"E9 OWL error: {str(e)}")
        
        # Test Turtle content (Task 2)
        ttl_file = e9_path / "SemTech_TTL_modified.ttl"
        if ttl_file.exists():
            try:
                content = ttl_file.read_text(encoding='utf-8')
                
                # Test Student concepts
                student_concepts = [
                    "Student",
                    "takes",
                    "hasStudentNumber",
                    "david_castro"
                ]
                
                for concept in student_concepts:
                    tests.append((f"E9 TTL {concept}", concept in content))
                    
            except Exception as e:
                tests.append(("E9 TTL analysis", False))
                self.errors.append(f"E9 TTL error: {str(e)}")
        
        # Test JSOnto JSON files (Task 3)
        if jsonto_path.exists():
            # Test classes.json
            classes_file = jsonto_path / "classes.json"
            if classes_file.exists():
                try:
                    with open(classes_file, 'r') as f:
                        classes_data = json.load(f)
                    tests.append(("E9 classes.json valid", True))
                    
                    # Check for LectureHall
                    classes_str = json.dumps(classes_data)
                    tests.append(("E9 LectureHall class", "LectureHall" in classes_str))
                    
                except Exception as e:
                    tests.append(("E9 classes.json valid", False))
                    self.errors.append(f"E9 classes.json error: {str(e)}")
            
            # Test objectProperties.json
            obj_props_file = jsonto_path / "objectProperties.json"
            if obj_props_file.exists():
                try:
                    with open(obj_props_file, 'r') as f:
                        obj_data = json.load(f)
                    tests.append(("E9 objectProperties.json valid", True))
                    
                    obj_str = json.dumps(obj_data)
                    tests.append(("E9 heldIn property", "heldIn" in obj_str))
                    tests.append(("E9 isUsedFor property", "isUsedFor" in obj_str))
                    tests.append(("E9 property characteristics", "functional" in obj_str))
                    
                except Exception as e:
                    tests.append(("E9 objectProperties.json valid", False))
                    self.errors.append(f"E9 objectProperties.json error: {str(e)}")
            
            # Test individuals.json
            individuals_file = jsonto_path / "individuals.json"
            if individuals_file.exists():
                try:
                    with open(individuals_file, 'r') as f:
                        ind_data = json.load(f)
                    tests.append(("E9 individuals.json valid", True))
                    
                    ind_str = json.dumps(ind_data)
                    tests.append(("E9 hs_13 individual", "hs_13" in ind_str))
                    tests.append(("E9 hasSquareMeterage", "hasSquareMeterage" in ind_str))
                    
                except Exception as e:
                    tests.append(("E9 individuals.json valid", False))
                    self.errors.append(f"E9 individuals.json error: {str(e)}")
        
        self.results["Exercise_9"] = tests
        self._print_test_results("Exercise 9", tests)
        
    def _print_test_results(self, exercise_name: str, tests: List[Tuple[str, bool]]):
        """Print test results for an exercise"""
        passed = sum(1 for _, result in tests if result)
        total = len(tests)
        
        print(f"\n✅ {exercise_name} Results: {passed}/{total} tests passed")
        
        for test_name, result in tests:
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"  {status}: {test_name}")
    
    def generate_test_report(self):
        """Generate comprehensive test report"""
        print("\n" + "=" * 60)
        print("📊 COMPREHENSIVE TEST REPORT")
        print("=" * 60)
        
        total_tests = 0
        total_passed = 0
        
        for exercise, tests in self.results.items():
            passed = sum(1 for _, result in tests if result)
            total = len(tests)
            total_tests += total
            total_passed += passed
            
            percentage = (passed / total * 100) if total > 0 else 0
            print(f"\n{exercise}: {passed}/{total} ({percentage:.1f}%)")
        
        overall_percentage = (total_passed / total_tests * 100) if total_tests > 0 else 0
        print(f"\n🎯 OVERALL SCORE: {total_passed}/{total_tests} ({overall_percentage:.1f}%)")
        
        if self.errors:
            print(f"\n⚠️  ERRORS ENCOUNTERED ({len(self.errors)}):")
            for error in self.errors:
                print(f"  - {error}")
        
        # Quality assessment
        if overall_percentage >= 95:
            print("\n🏆 EXCELLENT: Project is ready for submission!")
        elif overall_percentage >= 85:
            print("\n👍 GOOD: Minor issues to address")
        elif overall_percentage >= 70:
            print("\n⚠️  NEEDS WORK: Several issues to fix")
        else:
            print("\n❌ MAJOR ISSUES: Significant problems detected")

def main():
    """Main test execution"""
    if len(sys.argv) > 1:
        project_root = sys.argv[1]
    else:
        # Default to current directory
        project_root = os.getcwd()
    
    print(f"Testing project at: {project_root}")
    
    test_suite = OntologyTestSuite(project_root)
    test_suite.run_all_tests()

if __name__ == "__main__":
    main()
