
import ast


def analyze_python_file(file_path: str, source_code: str):
    """
    Analyze a Python file and extract its basic structure.
    """

    try:
        # Convert source code into an Abstract Syntax Tree
        tree = ast.parse(source_code)

        functions = []
        classes = []
        imports = []

        # Examine every element in the syntax tree
        for node in ast.walk(tree):

            # Find function definitions
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                functions.append({
                    "name": node.name,
                    "parameters": (
    [arg.arg for arg in node.args.posonlyargs]
    + [arg.arg for arg in node.args.args]
    + ([node.args.vararg.arg] if node.args.vararg else [])
    + [arg.arg for arg in node.args.kwonlyargs]
    + ([node.args.kwarg.arg] if node.args.kwarg else [])
),
                    
                    "description": ast.get_docstring(node),
                    "line_number": node.lineno,
                    "type": (
                        "async"
                        if isinstance(node, ast.AsyncFunctionDef)
                        else "normal"
                    )
                })

            # Find class definitions
            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)

            # Find normal imports
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)

            # Find from-import statements
            elif isinstance(node, ast.ImportFrom):
                imports.append(node.module or "")

        return {
            "file_path": file_path,
            "functions": functions,
            "classes": classes,
            "imports": imports,
            "status": "success"
        }

    except SyntaxError as error:
        return {
            "file_path": file_path,
            "functions": [],
            "classes": [],
            "imports": [],
            "status": "failed",
            "error": str(error)
        }
