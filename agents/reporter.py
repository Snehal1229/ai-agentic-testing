def generate_report(analysis):

    report = f'''
AI AGENT REPORT

Products below 1000: {analysis["below_1000"]}
Products above 1000: {analysis["above_1000"]}
Free products: {analysis["free_products"]}
'''

    return report
