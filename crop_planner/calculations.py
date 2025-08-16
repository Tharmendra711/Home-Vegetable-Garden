import math
from decimal import Decimal
from .models import Crop

def convert_spacing_to_meters(row_spacing_cm, in_row_spacing_cm):
    """Convert spacing from centimeters to meters"""
    return Decimal(row_spacing_cm) / 100, Decimal(in_row_spacing_cm) / 100

def apply_margins_and_walkways(plot_dimensions, margins):
    """Apply margins and walkways to plot dimensions"""
    border_margin = Decimal(margins.get('border', 0.5))
    walkway_width = Decimal(margins.get('walkway', 0.3))
    
    length = Decimal(plot_dimensions.get('length', 0))
    width = Decimal(plot_dimensions.get('width', 0))
    
    # Apply margins
    usable_length = length - (2 * border_margin)
    usable_width = width - (2 * border_margin)
    
    return usable_length, usable_width

def calculate_mono_crop_plants(length_m, width_m, row_spacing_m, in_row_spacing_m):
    """Calculate plant count for mono-cropping"""
    usable_length = length_m
    usable_width = width_m
    
    plants_per_row = math.floor(usable_length / row_spacing_m)
    num_rows = math.floor(usable_width / in_row_spacing_m)
    total_plants = plants_per_row * num_rows
    
    return {
        'plants_per_row': plants_per_row,
        'num_rows': num_rows,
        'total_plants': total_plants,
        'usable_length': usable_length,
        'usable_width': usable_width
    }

def calculate_intercrop_plants(plot_data, crops_data, allocation_method):
    """Calculate plant counts for intercropping"""
    results = []
    
    if allocation_method == 'equal':
        # Equal space allocation
        num_crops = len(crops_data)
        allocation_percent = 100 / num_crops
        
        for crop_data in crops_data:
            crop_id = crop_data.get('id')
            try:
                crop = Crop.objects.get(id=crop_id)
                row_spacing_m, in_row_spacing_m = convert_spacing_to_meters(
                    crop.row_spacing_cm, crop.in_row_spacing_cm
                )
                
                # Calculate allocated area
                allocated_length = plot_data['usable_length'] * (Decimal(allocation_percent) / 100)
                allocated_width = plot_data['usable_width']
                
                # Calculate plants for this crop
                crop_result = calculate_mono_crop_plants(
                    allocated_length, allocated_width, row_spacing_m, in_row_spacing_m
                )
                
                results.append({
                    'crop_name': crop.name,
                    'crop_id': crop.id,
                    'allocation_percent': allocation_percent,
                    'allocated_area_m2': allocated_length * allocated_width,
                    'allocated_length': allocated_length,
                    'allocated_width': allocated_width,
                    **crop_result
                })
                
            except Crop.DoesNotExist:
                results.append({
                    'crop_name': f'Crop ID {crop_id}',
                    'error': 'Crop not found'
                })
    
    elif allocation_method == 'custom':
        # Custom percentage allocation
        for crop_data in crops_data:
            crop_id = crop_data.get('id')
            allocation_percent = crop_data.get('allocation_percent', 0)
            
            try:
                crop = Crop.objects.get(id=crop_id)
                row_spacing_m, in_row_spacing_m = convert_spacing_to_meters(
                    crop.row_spacing_cm, crop.in_row_spacing_cm
                )
                
                # Calculate allocated area
                allocated_length = plot_data['usable_length'] * (Decimal(allocation_percent) / 100)
                allocated_width = plot_data['usable_width']
                
                # Calculate plants for this crop
                crop_result = calculate_mono_crop_plants(
                    allocated_length, allocated_width, row_spacing_m, in_row_spacing_m
                )
                
                results.append({
                    'crop_name': crop.name,
                    'crop_id': crop.id,
                    'allocation_percent': allocation_percent,
                    'allocated_area_m2': allocated_length * allocated_width,
                    'allocated_length': allocated_length,
                    'allocated_width': allocated_width,
                    **crop_result
                })
                
            except Crop.DoesNotExist:
                results.append({
                    'crop_name': f'Crop ID {crop_id}',
                    'error': 'Crop not found'
                })
    
    return results

def generate_detailed_ascii_diagram(plot_data, crop_results):
    """Generate detailed ASCII diagram showing crop zones with distinct symbols and proportionate spaces"""
    width = 80  # Diagram width in characters
    height = 25  # Diagram height in characters
    
    diagram = []
    diagram.append("=" * width)
    diagram.append("DETAILED PLOT LAYOUT - VEGSPACE SRI LANKA")
    diagram.append("=" * width)
    
    # Calculate scale factors for proportional representation
    scale_x = (width - 4) / plot_data['usable_length']  # -4 for borders
    scale_y = (height - 6) / plot_data['usable_width']  # -6 for borders and legend
    
    # Create the plot grid
    plot_grid = []
    for i in range(height - 6):
        row = []
        for j in range(width - 4):
            row.append(" ")
        plot_grid.append(row)
    
    # Define distinct symbols for different crop types
    crop_symbols = ["●", "◆", "▲", "■", "★", "♦"]
    
    # Add crop zones with distinct symbols and proportionate spaces
    current_x = 0
    
    for idx, crop in enumerate(crop_results):
        if 'error' in crop:
            continue
            
        # Calculate crop zone dimensions in diagram (proportionate to allocation)
        zone_width = max(1, int(crop['allocated_length'] * scale_x))
        zone_height = int(crop['allocated_width'] * scale_y)
        
        # Use distinct symbol for each crop type
        symbol = crop_symbols[idx % len(crop_symbols)]
        
        # Fill the zone with distinct crop symbols
        for y in range(min(zone_height, len(plot_grid))):
            for x in range(min(zone_width, len(plot_grid[0]))):
                if current_x + x < len(plot_grid[0]):
                    plot_grid[y][current_x + x] = symbol
        
        current_x += zone_width
    
    # Build the diagram
    diagram.append("  " + "#" * (width - 4))  # Top border
    
    for row in plot_grid:
        diagram.append("  #" + "".join(row) + "#")  # Side borders
    
    diagram.append("  " + "#" * (width - 4))  # Bottom border
    
    # Add legend
    diagram.append("")
    diagram.append("LEGEND:")
    diagram.append("# = Plot border")
    diagram.append("  = Empty space")
    
    # Add crop-specific symbols to legend
    for idx, crop in enumerate(crop_results):
        if 'error' not in crop:
            symbol = crop_symbols[idx % len(crop_symbols)]
            diagram.append(f"{symbol} = {crop['crop_name']}")
    
    # Add crop information with allocation percentages
    diagram.append("")
    diagram.append("CROP ALLOCATIONS:")
    for idx, crop in enumerate(crop_results):
        if 'error' not in crop:
            symbol = crop_symbols[idx % len(crop_symbols)]
            diagram.append(f"{symbol} {crop['crop_name']}: {crop['allocation_percent']:.1f}% ({crop['total_plants']} plants)")
    
    # Add plot information
    diagram.append("")
    diagram.append("PLOT INFORMATION:")
    diagram.append(f"Total Area: {plot_data['total_area_m2']:.2f} m²")
    diagram.append(f"Usable Length: {plot_data['usable_length']:.2f} m")
    diagram.append(f"Usable Width: {plot_data['usable_width']:.2f} m")
    
    # Add spacing information
    if crop_results and 'error' not in crop_results[0]:
        diagram.append("")
        diagram.append("SPACING INFORMATION:")
        for crop in crop_results:
            if 'error' not in crop:
                diagram.append(f"• {crop['crop_name']}: {crop['plants_per_row']} plants/row × {crop['num_rows']} rows")
    
    diagram.append("=" * width)
    
    return "\n".join(diagram)

def generate_plant_level_ascii_diagram(plot_data, crop_results):
    """Generate detailed ASCII diagram showing individual plant positions with distinct symbols"""
    width = 100  # Wider diagram for better detail
    height = 30  # Taller diagram for better detail
    
    diagram = []
    diagram.append("=" * width)
    diagram.append("PLANT-LEVEL PLOT LAYOUT - VEGSPACE SRI LANKA")
    diagram.append("=" * width)
    
    # Calculate scale factors for plant-level representation
    scale_x = (width - 4) / plot_data['usable_length']
    scale_y = (height - 8) / plot_data['usable_width']  # -8 for borders and legend
    
    # Create the plot grid
    plot_grid = []
    for i in range(height - 8):
        row = []
        for j in range(width - 4):
            row.append(" ")
        plot_grid.append(row)
    
    # Define distinct symbols for different crop types
    crop_symbols = ["●", "◆", "▲", "■", "★", "♦"]
    
    # Add individual plant positions
    current_x = 0
    
    for idx, crop in enumerate(crop_results):
        if 'error' in crop:
            continue
            
        # Calculate crop zone dimensions
        zone_width = max(1, int(crop['allocated_length'] * scale_x))
        zone_height = int(crop['allocated_width'] * scale_y)
        
        # Calculate plant spacing in diagram
        if crop['plants_per_row'] > 0 and crop['num_rows'] > 0:
            plant_spacing_x = max(1, zone_width // crop['plants_per_row'])
            plant_spacing_y = max(1, zone_height // crop['num_rows'])
        else:
            plant_spacing_x = plant_spacing_y = 1
        
        # Get distinct symbol for this crop
        symbol = crop_symbols[idx % len(crop_symbols)]
        
        # Place individual plants
        for row_idx in range(crop['num_rows']):
            for col_idx in range(crop['plants_per_row']):
                # Calculate plant position in diagram
                plant_x = current_x + (col_idx * plant_spacing_x) + (plant_spacing_x // 2)
                plant_y = (row_idx * plant_spacing_y) + (plant_spacing_y // 2)
                
                # Ensure plant is within bounds
                if (plant_x < len(plot_grid[0]) and plant_y < len(plot_grid) and 
                    plant_x >= 0 and plant_y >= 0):
                    plot_grid[plant_y][plant_x] = symbol
        
        current_x += zone_width
    
    # Build the diagram
    diagram.append("  " + "#" * (width - 4))  # Top border
    
    for row in plot_grid:
        diagram.append("  #" + "".join(row) + "#")  # Side borders
    
    diagram.append("  " + "#" * (width - 4))  # Bottom border
    
    # Add legend
    diagram.append("")
    diagram.append("LEGEND:")
    diagram.append("# = Plot border")
    diagram.append("  = Empty space")
    
    # Add crop-specific symbols to legend
    for idx, crop in enumerate(crop_results):
        if 'error' not in crop:
            symbol = crop_symbols[idx % len(crop_symbols)]
            diagram.append(f"{symbol} = {crop['crop_name']} plant")
    
    # Add crop information
    diagram.append("")
    diagram.append("CROP DETAILS:")
    for idx, crop in enumerate(crop_results):
        if 'error' not in crop:
            symbol = crop_symbols[idx % len(crop_symbols)]
            diagram.append(f"{symbol} {crop['crop_name']}: {crop['total_plants']} plants ({crop['plants_per_row']}×{crop['num_rows']})")
    
    diagram.append("=" * width)
    
    return "\n".join(diagram)

def calculate_plant_counts(plot_shape, plot_dimensions, margins, crops_data, allocation_method):
    """Main function to calculate plant counts"""
    
    # Apply margins and walkways
    usable_length, usable_width = apply_margins_and_walkways(plot_dimensions, margins)
    
    plot_data = {
        'usable_length': usable_length,
        'usable_width': usable_width,
        'total_area_m2': usable_length * usable_width
    }
    
    # Handle different plot shapes
    if plot_shape == 'circle':
        # Convert circle to equivalent rectangle
        diameter = plot_dimensions.get('diameter', 0)
        radius = Decimal(diameter) / 2
        # Use inscribed square for conservative estimate
        usable_length = usable_width = radius * math.sqrt(2)
        plot_data['usable_length'] = usable_length
        plot_data['usable_width'] = usable_width
        plot_data['total_area_m2'] = usable_length * usable_width
    
    # Calculate plant counts
    if len(crops_data) == 1:
        # Mono-cropping
        crop_data = crops_data[0]
        crop_id = crop_data.get('id')
        
        try:
            crop = Crop.objects.get(id=crop_id)
            row_spacing_m, in_row_spacing_m = convert_spacing_to_meters(
                crop.row_spacing_cm, crop.in_row_spacing_m
            )
            
            result = calculate_mono_crop_plants(
                usable_length, usable_width, row_spacing_m, in_row_spacing_m
            )
            
            crop_results = [{
                'crop_name': crop.name,
                'crop_id': crop.id,
                'allocation_percent': 100,
                'allocated_area_m2': plot_data['total_area_m2'],
                'allocated_length': usable_length,
                'allocated_width': usable_width,
                **result
            }]
            
            # Generate ASCII diagrams
            ascii_diagram = generate_detailed_ascii_diagram(plot_data, crop_results)
            plant_level_diagram = generate_plant_level_ascii_diagram(plot_data, crop_results)
            
            return {
                'plot_data': plot_data,
                'crops': crop_results,
                'ascii_diagram': ascii_diagram,
                'plant_level_diagram': plant_level_diagram
            }
            
        except Crop.DoesNotExist:
            return {
                'error': f'Crop with ID {crop_id} not found'
            }
    
    else:
        # Intercropping
        crop_results = calculate_intercrop_plants(plot_data, crops_data, allocation_method)
        
        # Generate ASCII diagrams
        ascii_diagram = generate_detailed_ascii_diagram(plot_data, crop_results)
        plant_level_diagram = generate_plant_level_ascii_diagram(plot_data, crop_results)
        
        return {
            'plot_data': plot_data,
            'crops': crop_results,
            'ascii_diagram': ascii_diagram,
            'plant_level_diagram': plant_level_diagram
        }