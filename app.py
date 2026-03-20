from flask import Flask, render_template, request, redirect
from models import Business, BusinessDirectory

app = Flask(__name__)

directory = BusinessDirectory()