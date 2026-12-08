"""ANGEL GABRIEL HARNÁNDEZ JARAMILLO"""
import unittest
from edades import validar_edad

def test_limites_incluidos(self):

    self.assertEqual(validar_edad(0), 0)
    self.assertEqual(validar_edad(120), 120)