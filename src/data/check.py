"""
Data validation functions
"""

import logging

import duckdb
import pandas as pd

logger = logging.getLogger(__name__)


def check_code_commune_formatting(
    connection: duckdb.DuckDBPyConnection,
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
    df: pd.DataFrame,
>>>>>>> e9352e1d955f720cca20e30bd55e9230907372e0
>>>>>>> 9f91942fa7a6a039111f5c5564a5a3bc20c3fa5b
):
    """Check that code_commune has 5 characters and starts with the department"""

    query = (
        "SELECT COUNT(*) AS n_bad "
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
        "FROM df "
>>>>>>> e9352e1d955f720cca20e30bd55e9230907372e0
>>>>>>> 9f91942fa7a6a039111f5c5564a5a3bc20c3fa5b
        "WHERE length(code_commune) <> 5 "
        "OR NOT starts_with(code_commune, code_departement)"
    )

    bad = connection.sql(query).fetchall()[0][0]

    if bad == 0:
        logger.info(
            "Test OK: code_commune always has 5 characters starting with the department"
        )
    else:
        logger.warning(f"Issue in code_commune: {bad} malformed codes")


def check_missing_values(
    connection: duckdb.DuckDBPyConnection,
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 9f91942fa7a6a039111f5c5564a5a3bc20c3fa5b
    variable: str = "valeur_fonciere",
    table: str = "dvf",
):
    """Count the missing values of a variable"""

    query = f"SELECT COUNT(*) AS n_missing FROM {table} WHERE {variable} IS NULL"
<<<<<<< HEAD
=======
=======
    df: pd.DataFrame,
    variable: str = "valeur_fonciere",
):
    """Count the missing values of a variable"""

    query = f"SELECT COUNT(*) AS n_missing FROM df WHERE {variable} IS NULL"
>>>>>>> e9352e1d955f720cca20e30bd55e9230907372e0
>>>>>>> 9f91942fa7a6a039111f5c5564a5a3bc20c3fa5b

    n_missing = connection.sql(query).fetchall()[0][0]

    message_ok = f"No missing values for variable {variable}"
    message_warn = f"{n_missing} missing values for variable {variable}"
    if n_missing == 0:
        logger.info(message_ok)
    else:
        logger.warning(message_warn)


def check_unseen_categories(
    train_dataset: pd.DataFrame,
    test_dataset: pd.DataFrame,
    variable: str,
):
    """Check that every test category also appears in the training set

    Unseen categories are encoded as unknown (-1): the model has learned nothing
    about them, so their predictions are unreliable.
    """

    if set(test_dataset[variable].dropna().unique()) - set(
        train_dataset[variable].dropna().unique()
    ):
        logger.warning(f"Categories of {variable} missing from the training set")
    else:
        logger.info(f"All test categories of {variable} are known to the model")
