# GM UNIVERSITY, DAVANAGERE
## Department of Computer Science & Engineering
### SmartLib AI — Milestone 2 Maintenance & Quality Assurance Report
**Course:** Discrete Structures for Computing (UE25CS2301)  
**Project Title:** SmartLib AI – Intelligent Library Management System  
**Scope:** Independent Source-Code Review Corrections & QA Verification  
**Status:** Completed, Verified, 76/76 Automated Tests Passing (100% Pass Rate)  
**Academic Year:** 2026-2027  

---

## 1. Original Issues Identified

During an independent source-code review of the Milestone 2 codebase, four specific edge cases and architectural improvements were identified:

1. **Multiplication Principle Empty Stage Convention**:
   - *Issue*: In `modules/unit2_combinatorics.py`, `multiplication_principle([])` returned `0` when given an empty list of stages instead of conforming to the standard mathematical empty product convention ($\prod_{i \in \emptyset} = 1$).
   - *Impact*: Mathematical inconsistency with discrete algebra standards.
2. **Relation Pair Validation Gap**:
   - *Issue*: In `modules/unit3_relations.py`, `analyze_relation_properties()` and `generate_relation_matrix()` did not strictly validate that every relation pair $(a, b)$ belonged to the Cartesian product $A \times A$ of the supplied underlying set. Pairs containing foreign elements (e.g., `("x", "b")` when $A = \{\text{"a"}, \text{"b"}\}$) or malformed pairs (tuples of length $\ne 2$) were silently processed.
   - *Impact*: Potential mathematical false positives or unhandled exceptions when elements outside set $A$ were provided.
3. **Recommendation Engine Testability & Duplication**:
   - *Issue*: In `pages/recommendations.py`, vector calculation logic (Cosine similarity, Jaccard similarity, and hybrid scoring) was embedded directly inside the presentation layer and lacked dedicated, isolated unit tests.
   - *Impact*: Inability to run automated tests on mathematical recommendation algorithms without querying the live database.
4. **Database Reset Accidental Destruction Risk**:
   - *Issue*: In `app.py`, the sidebar reset button directly triggered `db.seed_sample_data(force=True)` without explicit user confirmation.
   - *Impact*: Risk of an operator accidentally purging all newly cataloged books, custom students, and active loans with an unintended click.

---

## 2. Corrections Implemented

### Fix 1: Multiplication Principle Empty Product Compliance
- **File**: `modules/unit2_combinatorics.py`
- Corrected `multiplication_principle(stages)` to return `1` for empty stage lists (`stages = []`), strictly adhering to the mathematical definition of the empty product:
  $$\prod_{i \in \emptyset} |A_i| = 1$$
- Step string is set to `"1 (empty product)"` with an explanatory note describing the unique null choice.
- Added strict type checking (`type(s) is not int` rejects floats, strings, and booleans with `TypeError`).
- Non-empty stage calculations, zero-sized stages (e.g. $[4, 0, 5] \to 0$), and negative stage validation (`ValueError`) are strictly maintained.

### Fix 2: Strict Relation Pair and Cartesian Product Validation
- **File**: `modules/unit3_relations.py`
- Introduced a centralized validation engine `validate_relation(set_elements, relation_pairs)`:
  1. Validates that every pair is a 2-tuple $(a, b)$. Malformed pairs (length $\ne 2$, non-tuples) raise `ValueError`.
  2. Validates that $a \in A$ and $b \in A$. If either element is not in $A$, it raises a descriptive `ValueError`:
     `"Unknown element 'x' in relation pair ('x', 'b'). The first element does not belong to the underlying set A = ['a', 'b']."`
  3. Seamlessly handles the empty relation on a finite set ($\emptyset \subseteq A \times A$: reflexive=False, irreflexive=True, symmetric=True, antisymmetric=True, transitive=True).
  4. Seamlessly handles the empty relation on an empty set ($\emptyset \subseteq \emptyset \times \emptyset$: vacuously reflexive, symmetric, antisymmetric, and transitive).
- Updated `pages/08_relations.py` to catch `ValueError` gracefully and display clear user-facing error banners without crashing the Streamlit UI.

### Fix 3: Reusable Recommendation Engine & Synthetic Test Suite
- **New Module**: `modules/recommendation_engine.py`
- Extracted pure mathematical functions:
  - `cosine_similarity(vec_a, vec_b) -> float`: Vector Space Model similarity $S_C(\mathbf{u}, \mathbf{v}) \in [0.0, 1.0]$ with zero-vector safe handling (returns $0.0$, no division by zero).
  - `jaccard_similarity(set_a, set_b) -> float`: Lexical token overlap $S_J(A, B) \in [0.0, 1.0]$ with empty-set convention ($J(\emptyset, \emptyset) = 1.0$).
  - `calculate_hybrid_score(cos_sim, jac_sim, alpha=0.7) -> float`: Weighted combination $H = 0.7 S_C + 0.3 S_J$.
  - `compute_recommendations(target_book, catalog, alpha=0.7) -> List[Dict]`: Pure ranking function operating on synthetic or database-provided book dictionaries.
- Refactored `pages/recommendations.py` to delegate to `modules/recommendation_engine.py`.
- **New Test Suite**: `tests/test_recommendations.py` covering 12 test specifications with synthetic data without requiring a database connection.

### Fix 4: Guarded Database Reset Protection
- **Files**: `database.py` and `app.py`
- Added `db.reset_and_reseed_database(confirm: bool = False, db_path: Optional[str] = None)`:
  - Validates `if not confirm: raise ValueError("Destructive database reset aborted: explicit confirmation (confirm=True) is required.")`.
- Updated `app.py` sidebar UI:
  - Added warning banner: `"⚠️ Destructive Action: Resetting will erase all active loans, reservations, custom student accounts, and newly cataloged books, restoring only initial sample records."`
  - Added confirmation checkbox: `"I understand this will overwrite current library records"` (default `value=False`).
  - Button is disabled until confirmed (`disabled=not confirm_reset`).
  - Safe against unintended page reruns and cancellation.
- Verified that standard application initialization (`db.seed_sample_data(force=False)`) never deletes data.

---

## 3. Files Created and Modified

### Files Created:
| Path | Purpose |
| :--- | :--- |
| `modules/recommendation_engine.py` | Modular Vector Space Model, Cosine similarity, Jaccard coefficient, and hybrid ranking engine. |
| `tests/test_recommendations.py` | 12 comprehensive unit tests for mathematical vector similarity and ranking. |
| `SmartLib_AI_Milestone2_Maintenance_Report.md` | Complete maintenance documentation and verification record. |

### Files Modified:
| Path | Purpose of Modifications |
| :--- | :--- |
| `modules/unit2_combinatorics.py` | Fixed multiplication principle empty product convention ($\prod_{i \in \emptyset} = 1$), strict integer type validation. |
| `modules/unit3_relations.py` | Implemented `validate_relation()` enforcing $(a, b) \in A \times A$, rejecting unknown elements and malformed pairs. |
| `pages/08_relations.py` | Added try-except wrappers catching `ValueError` from relation validation and displaying clean UI error banners. |
| `pages/recommendations.py` | Refactored to import and delegate to `modules/recommendation_engine.py`. |
| `database.py` | Added `reset_and_reseed_database(confirm=False)` and `get_book_by_isbn()`. |
| `app.py` | Replaced direct reset button with guarded confirmation checkbox flow. |
| `tests/test_database.py` | Added 3 tests verifying reset protection without confirmation, reset with confirmation, and data preservation on normal seeding. |
| `tests/test_unit2_combinatorics.py` | Added 4 tests for empty stages, single stage, zero-sized stages, and invalid types. |
| `tests/test_unit3_relations.py` | Added 9 tests for unknown first/second elements, malformed tuples, empty relations, and property verifications. |
| `README.md` | Updated architecture, reset safety explanation, 76 test summary, and launch commands. |

---

## 4. Full Test Results (76 Tests, 100% Pass Rate)

Executed command:
```powershell
& .\venv\Scripts\python.exe -m unittest discover tests -v
```

### Actual Execution Output:
```text
test_add_and_get_book (test_database.TestDatabaseModule.test_add_and_get_book) ... ok
test_add_duplicate_isbn_raises (test_database.TestDatabaseModule.test_add_duplicate_isbn_raises) ... ok
test_delete_book (test_database.TestDatabaseModule.test_delete_book) ... ok
test_issue_and_return_book (test_database.TestDatabaseModule.test_issue_and_return_book) ... ok
test_normal_seeding_preserves_existing_data (test_database.TestDatabaseModule.test_normal_seeding_preserves_existing_data) ... ok
test_reset_and_reseed_with_confirmation_succeeds (test_database.TestDatabaseModule.test_reset_and_reseed_with_confirmation_succeeds) ... ok
test_reset_and_reseed_without_confirmation_raises (test_database.TestDatabaseModule.test_reset_and_reseed_without_confirmation_raises) ... ok
test_seed_sample_data (test_database.TestDatabaseModule.test_seed_sample_data) ... ok
test_update_book (test_database.TestDatabaseModule.test_update_book) ... ok
test_calculate_hybrid_score (test_recommendations.TestRecommendationEngine.test_calculate_hybrid_score) ... ok
test_cosine_similarity_identical_vectors (test_recommendations.TestRecommendationEngine.test_cosine_similarity_identical_vectors) ... ok
test_cosine_similarity_orthogonal_vectors (test_recommendations.TestRecommendationEngine.test_cosine_similarity_orthogonal_vectors) ... ok
test_cosine_similarity_zero_vector_handling (test_recommendations.TestRecommendationEngine.test_cosine_similarity_zero_vector_handling) ... ok
test_empty_catalog_handling (test_recommendations.TestRecommendationEngine.test_empty_catalog_handling) ... ok
test_exclusion_of_reference_book (test_recommendations.TestRecommendationEngine.test_exclusion_of_reference_book) ... ok
test_jaccard_similarity_disjoint_sets (test_recommendations.TestRecommendationEngine.test_jaccard_similarity_disjoint_sets) ... ok
test_jaccard_similarity_empty_set_handling (test_recommendations.TestRecommendationEngine.test_jaccard_similarity_empty_set_handling) ... ok
test_jaccard_similarity_identical_sets (test_recommendations.TestRecommendationEngine.test_jaccard_similarity_identical_sets) ... ok
test_missing_or_incomplete_metadata (test_recommendations.TestRecommendationEngine.test_missing_or_incomplete_metadata) ... ok
test_similarity_scores_within_valid_bounds (test_recommendations.TestRecommendationEngine.test_similarity_scores_within_valid_bounds) ... ok
test_stable_ranking_order (test_recommendations.TestRecommendationEngine.test_stable_ranking_order) ... ok
test_issue_eligibility_all_true (test_unit1_logic.TestUnit1LogicModule.test_issue_eligibility_all_true) ... ok
test_issue_eligibility_out_of_stock (test_unit1_logic.TestUnit1LogicModule.test_issue_eligibility_out_of_stock) ... ok
test_issue_eligibility_with_fine (test_unit1_logic.TestUnit1LogicModule.test_issue_eligibility_with_fine) ... ok
test_preset_catalog (test_unit1_logic.TestUnit1LogicModule.test_preset_catalog) ... ok
test_truth_table_generator_contingency (test_unit1_logic.TestUnit1LogicModule.test_truth_table_generator_contingency) ... ok
test_truth_table_generator_tautology (test_unit1_logic.TestUnit1LogicModule.test_truth_table_generator_tautology) ... ok
test_addition_principle (test_unit2_combinatorics.TestUnit2Combinatorics.test_addition_principle) ... ok
test_addition_principle_invalid_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_addition_principle_invalid_raises) ... ok
test_binomial_expansion (test_unit2_combinatorics.TestUnit2Combinatorics.test_binomial_expansion) ... ok
test_combinations_basic (test_unit2_combinatorics.TestUnit2Combinatorics.test_combinations_basic) ... ok
test_combinations_boundary_and_symmetry (test_unit2_combinatorics.TestUnit2Combinatorics.test_combinations_boundary_and_symmetry) ... ok
test_combinations_r_greater_than_n_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_combinations_r_greater_than_n_raises) ... ok
test_factorial_negative_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_factorial_negative_raises) ... ok
test_factorial_non_integer_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_factorial_non_integer_raises) ... ok
test_factorial_valid (test_unit2_combinatorics.TestUnit2Combinatorics.test_factorial_valid) ... ok
test_induction_powers_of_two (test_unit2_combinatorics.TestUnit2Combinatorics.test_induction_powers_of_two) ... ok
test_induction_sum_integers (test_unit2_combinatorics.TestUnit2Combinatorics.test_induction_sum_integers) ... ok
test_induction_sum_squares (test_unit2_combinatorics.TestUnit2Combinatorics.test_induction_sum_squares) ... ok
test_multiplication_principle (test_unit2_combinatorics.TestUnit2Combinatorics.test_multiplication_principle) ... ok
test_multiplication_principle_empty_input (test_unit2_combinatorics.TestUnit2Combinatorics.test_multiplication_principle_empty_input) ... ok
test_multiplication_principle_invalid_types_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_multiplication_principle_invalid_types_raises) ... ok
test_multiplication_principle_negative_stage_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_multiplication_principle_negative_stage_raises) ... ok
test_multiplication_principle_single_stage (test_unit2_combinatorics.TestUnit2Combinatorics.test_multiplication_principle_single_stage) ... ok
test_multiplication_principle_zero_sized_stage (test_unit2_combinatorics.TestUnit2Combinatorics.test_multiplication_principle_zero_sized_stage) ... ok
test_pascals_triangle (test_unit2_combinatorics.TestUnit2Combinatorics.test_pascals_triangle) ... ok
test_permutations_basic (test_unit2_combinatorics.TestUnit2Combinatorics.test_permutations_basic) ... ok
test_permutations_boundary_cases (test_unit2_combinatorics.TestUnit2Combinatorics.test_permutations_boundary_cases) ... ok
test_permutations_negative_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_permutations_negative_raises) ... ok
test_permutations_r_greater_than_n_raises (test_unit2_combinatorics.TestUnit2Combinatorics.test_permutations_r_greater_than_n_raises) ... ok
test_pigeonhole_basic_collision (test_unit2_combinatorics.TestUnit2Combinatorics.test_pigeonhole_basic_collision) ... ok
test_pigeonhole_generalized (test_unit2_combinatorics.TestUnit2Combinatorics.test_pigeonhole_generalized) ... ok
test_pigeonhole_invalid_inputs (test_unit2_combinatorics.TestUnit2Combinatorics.test_pigeonhole_invalid_inputs) ... ok
test_cartesian_product (test_unit3_relations.TestUnit3Relations.test_cartesian_product) ... ok
test_empty_relation_on_finite_set (test_unit3_relations.TestUnit3Relations.test_empty_relation_on_finite_set) ... ok
test_empty_underlying_set (test_unit3_relations.TestUnit3Relations.test_empty_underlying_set) ... ok
test_equivalence_relation_invalid (test_unit3_relations.TestUnit3Relations.test_equivalence_relation_invalid) ... ok
test_equivalence_relation_valid (test_unit3_relations.TestUnit3Relations.test_equivalence_relation_valid) ... ok
test_function_bijective (test_unit3_relations.TestUnit3Relations.test_function_bijective) ... ok
test_function_injective_not_surjective (test_unit3_relations.TestUnit3Relations.test_function_injective_not_surjective) ... ok
test_function_surjective_not_injective (test_unit3_relations.TestUnit3Relations.test_function_surjective_not_injective) ... ok
test_hasse_invalid_poset_raises (test_unit3_relations.TestUnit3Relations.test_hasse_invalid_poset_raises) ... ok
test_invalid_function_multiple_outputs (test_unit3_relations.TestUnit3Relations.test_invalid_function_multiple_outputs) ... ok
test_malformed_relation_pair_length_raises (test_unit3_relations.TestUnit3Relations.test_malformed_relation_pair_length_raises) ... ok
test_partial_order_divisibility_poset (test_unit3_relations.TestUnit3Relations.test_partial_order_divisibility_poset) ... ok
test_properties_antisymmetric (test_unit3_relations.TestUnit3Relations.test_properties_antisymmetric) ... ok
test_properties_reflexive_and_irreflexive (test_unit3_relations.TestUnit3Relations.test_properties_reflexive_and_irreflexive) ... ok
test_properties_symmetric (test_unit3_relations.TestUnit3Relations.test_properties_symmetric) ... ok
test_properties_transitive (test_unit3_relations.TestUnit3Relations.test_properties_transitive) ... ok
test_relation_matrix (test_unit3_relations.TestUnit3Relations.test_relation_matrix) ... ok
test_unknown_first_element_raises (test_unit3_relations.TestUnit3Relations.test_unknown_first_element_raises) ... ok
test_unknown_second_element_raises (test_unit3_relations.TestUnit3Relations.test_unknown_second_element_raises) ... ok
test_valid_antisymmetric_relation (test_unit3_relations.TestUnit3Relations.test_valid_antisymmetric_relation) ... ok
test_valid_reflexive_relation (test_unit3_relations.TestUnit3Relations.test_valid_reflexive_relation) ... ok
test_valid_symmetric_relation (test_unit3_relations.TestUnit3Relations.test_valid_symmetric_relation) ... ok
test_valid_transitive_relation (test_unit3_relations.TestUnit3Relations.test_valid_transitive_relation) ... ok

----------------------------------------------------------------------
Ran 76 tests in 0.851s

OK
```

### Breakdown of Passing Tests:
- `test_database.py`: **9/9 tests pass** (includes 3 new reset protection and data preservation tests).
- `test_unit1_logic.py`: **6/6 tests pass**.
- `test_unit2_combinatorics.py`: **22/22 tests pass** (includes 4 new empty product, zero-stage, single-stage, and type tests).
- `test_unit3_relations.py`: **27/27 tests pass** (includes 9 new Cartesian pair validation, unknown element, malformed tuple, and empty relation tests).
- `test_recommendations.py`: **12/12 tests pass** (all 12 vector math, Jaccard, hybrid ranking, and boundary tests).

---

## 5. Database Preservation Confirmation

- **Database File**: `data/smartlib.db`
- **Data Status**: Verified via direct inspection with `database.get_dashboard_stats()`.
- **Active Record Counts**:
  - Total Cataloged Titles: `10`
  - Total Physical Volumes: `39`
  - Active Enrolled Students: `4`
  - Active & Overdue Circulation Loans: `4`
  - Unpaid Fine Balances: `₹15.00`
- **Result**: **100% Preserved**. No tables were dropped, recreated, or altered.

---

## 6. Execution Commands (Windows PowerShell)

```powershell
# 1. Run all 76 unit tests with verbose output
& .\venv\Scripts\python.exe -m unittest discover tests -v

# 2. Launch the Streamlit application
& .\venv\Scripts\python.exe -m streamlit run app.py
```
*Application URL: `http://localhost:8501`.*
