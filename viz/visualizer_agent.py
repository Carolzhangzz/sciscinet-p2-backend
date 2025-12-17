"""
Visualizer Agent - Self-check Vega-Lite specifications
"""

def visualizer_self_check(spec):
    """
    Simple self-check for Vega-Lite spec
    Returns the spec with basic validation
    
    Args:
        spec: dict - Vega-Lite specification
        
    Returns:
        dict - Validated Vega-Lite specification
    """
    
    # If spec is None or empty, return empty dict
    if not spec:
        return {}
    
    # If spec is already a valid dict, just ensure required fields
    if isinstance(spec, dict):
        # Ensure basic Vega-Lite structure
        if "$schema" not in spec:
            spec["$schema"] = "https://vega.github.io/schema/vega-lite/v5.json"
        
        # Ensure mark type exists
        if "mark" not in spec:
            spec["mark"] = "bar"
        
        # Ensure encoding exists
        if "encoding" not in spec:
            spec["encoding"] = {}
        
        return spec
    
    # If spec is not a dict, return empty spec
    return {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "mark": "bar",
        "encoding": {},
        "data": {"values": []}
    }


def visualizer_self_check_verbose(spec):
    """
    Detailed self-check with status reporting
    
    Returns:
        tuple: (status, check_result)
            status: "valid" | "fixed" | "invalid"
            check_result: dict with "spec" and optional "issues"
    """
    
    issues = []
    
    # Check if spec is dict
    if not isinstance(spec, dict):
        return "invalid", {
            "spec": {},
            "issues": ["Spec is not a dictionary"]
        }
    
    # Check required fields
    if "$schema" not in spec:
        issues.append("Missing $schema field")
        spec["$schema"] = "https://vega.github.io/schema/vega-lite/v5.json"
    
    if "mark" not in spec:
        issues.append("Missing mark field")
        spec["mark"] = "bar"
    
    if "encoding" not in spec:
        issues.append("Missing encoding field")
        spec["encoding"] = {}
    
    if "data" not in spec:
        issues.append("Missing data field")
    
    # Determine status
    if len(issues) == 0:
        status = "valid"
    else:
        status = "fixed"
    
    return status, {
        "spec": spec,
        "issues": issues if issues else None
    }