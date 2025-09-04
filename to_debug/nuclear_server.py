#!/usr/bin/env python3
"""
Nuclear Energy MCP Server
Provides comprehensive nuclear energy information through MCP protocol
"""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional, Sequence
from datetime import datetime, timedelta

from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.types import (
    Resource, 
    Tool, 
    Prompt,
    TextContent,
    ImageContent,
    EmbeddedResource
)
from pydantic import AnyUrl

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("nuclear-server")

class NuclearServer:
    def __init__(self):
        self.server = Server("nuclear-server")
        self.setup_handlers()
        
        # Sample nuclear data
        self.reactor_data = {
            "pwr": {
                "name": "Pressurized Water Reactor",
                "type": "PWR",
                "thermal_efficiency": 33,
                "coolant": "Light water",
                "moderator": "Light water",
                "fuel": "Low-enriched uranium (3-5% U-235)",
                "operating_pressure": "15.5 MPa",
                "operating_temperature": "315°C",
                "advantages": ["Proven technology", "High safety margin", "Compact design"],
                "disadvantages": ["High pressure system", "Requires enriched uranium"]
            },
            "bwr": {
                "name": "Boiling Water Reactor",
                "type": "BWR", 
                "thermal_efficiency": 34,
                "coolant": "Light water",
                "moderator": "Light water",
                "fuel": "Low-enriched uranium (2-4% U-235)",
                "operating_pressure": "7 MPa",
                "operating_temperature": "285°C",
                "advantages": ["Simpler design", "Direct cycle", "Lower pressure"],
                "disadvantages": ["Radioactive steam in turbine", "Complex control"]
            }
        }
        
        self.safety_systems = {
            "eccs": "Emergency Core Cooling System",
            "containment": "Containment Structure", 
            "control_rods": "Control Rod System",
            "scram": "Emergency Shutdown System"
        }

    def setup_handlers(self):
        @self.server.list_resources()
        async def handle_list_resources() -> List[Resource]:
            """List all available nuclear energy resources"""
            return [
                # Text resource - Reactor specifications
                Resource(
                    uri=AnyUrl("nuclear://reactors/pwr/specs"),
                    name="PWR Reactor Specifications",
                    description="Detailed specifications for Pressurized Water Reactors",
                    mimeType="text/plain"
                ),
                
                # JSON resource - Safety systems data
                Resource(
                    uri=AnyUrl("nuclear://safety/systems"),
                    name="Nuclear Safety Systems",
                    description="Comprehensive nuclear safety systems database",
                    mimeType="application/json"
                ),
                
                # Binary resource - Nuclear facility diagram  
                Resource(
                    uri=AnyUrl("nuclear://diagrams/reactor-schematic"),
                    name="Nuclear Reactor Schematic",
                    description="Technical schematic of nuclear reactor components", 
                    mimeType="image/svg+xml"
                ),
                
                # Blob resource - Simulation data
                Resource(
                    uri=AnyUrl("nuclear://simulations/thermal-analysis"),
                    name="Thermal Analysis Data",
                    description="Reactor thermal analysis simulation results",
                    mimeType="application/octet-stream"
                )
            ]

        @self.server.read_resource()
        async def handle_read_resource(uri: AnyUrl) -> str | bytes:
            """Read specific nuclear energy resource content"""
            uri_str = str(uri)
            
            if uri_str == "nuclear://reactors/pwr/specs":
                # Text resource
                pwr = self.reactor_data["pwr"]
                return f"""Pressurized Water Reactor (PWR) Specifications

Name: {pwr['name']}
Type: {pwr['type']}
Thermal Efficiency: {pwr['thermal_efficiency']}%
Coolant: {pwr['coolant']}
Moderator: {pwr['moderator']}
Fuel: {pwr['fuel']}
Operating Pressure: {pwr['operating_pressure']}
Operating Temperature: {pwr['operating_temperature']}

Advantages:
{chr(10).join(f"- {adv}" for adv in pwr['advantages'])}

Disadvantages:
{chr(10).join(f"- {dis}" for dis in pwr['disadvantages'])}

Generated: {datetime.now().isoformat()}
"""
            
            elif uri_str == "nuclear://safety/systems":
                # JSON resource
                safety_data = {
                    "nuclear_safety_systems": self.safety_systems,
                    "defense_in_depth": {
                        "level_1": "Prevention of abnormal operation and failures",
                        "level_2": "Control of abnormal operation and detection of failures", 
                        "level_3": "Control of accidents within design basis",
                        "level_4": "Control of severe plant conditions",
                        "level_5": "Mitigation of radiological consequences"
                    },
                    "last_updated": datetime.now().isoformat()
                }
                return json.dumps(safety_data, indent=2)
            
            elif uri_str == "nuclear://diagrams/reactor-schematic":
                # Binary resource (SVG)
                svg_content = """<?xml version="1.0" encoding="UTF-8"?>
<svg width="400" height="300" xmlns="http://www.w3.org/2000/svg">
  <rect width="400" height="300" fill="#f0f8ff" stroke="#000" stroke-width="2"/>
  <text x="200" y="30" text-anchor="middle" font-size="16" font-weight="bold">Nuclear Reactor Schematic</text>
  
  <!-- Reactor Vessel -->
  <rect x="150" y="80" width="100" height="120" fill="#c0c0c0" stroke="#000" stroke-width="2"/>
  <text x="200" y="75" text-anchor="middle" font-size="12">Reactor Vessel</text>
  
  <!-- Control Rods -->
  <rect x="170" y="60" width="8" height="40" fill="#333"/>
  <rect x="185" y="60" width="8" height="40" fill="#333"/>
  <rect x="200" y="60" width="8" height="40" fill="#333"/>
  <rect x="215" y="60" width="8" height="40" fill="#333"/>
  <text x="195" y="55" text-anchor="middle" font-size="10">Control Rods</text>
  
  <!-- Fuel Assemblies -->
  <rect x="160" y="100" width="80" height="80" fill="#ffff00" stroke="#000"/>
  <text x="200" y="145" text-anchor="middle" font-size="10">Fuel Core</text>
  
  <!-- Steam Generator -->
  <circle cx="320" cy="140" r="40" fill="#87ceeb" stroke="#000" stroke-width="2"/>
  <text x="320" y="145" text-anchor="middle" font-size="10">Steam Generator</text>
  
  <!-- Primary Loop -->
  <path d="M250 120 Q300 120 320 100" stroke="#ff0000" stroke-width="4" fill="none"/>
  <path d="M320 180 Q300 200 250 160" stroke="#0000ff" stroke-width="4" fill="none"/>
  
  <!-- Labels -->
  <text x="270" y="110" font-size="8">Hot Leg</text>
  <text x="270" y="195" font-size="8">Cold Leg</text>
  
  <!-- Containment -->
  <circle cx="200" cy="150" r="140" fill="none" stroke="#000" stroke-width="3" stroke-dasharray="10,5"/>
  <text x="80" y="30" font-size="10">Containment Structure</text>
</svg>"""
                return svg_content.encode('utf-8')
            
            elif uri_str == "nuclear://simulations/thermal-analysis":
                # Blob resource (binary simulation data)
                # Simulated thermal analysis data as binary
                thermal_data = {
                    "timestamp": datetime.now().isoformat(),
                    "core_temperature": 315.5,
                    "coolant_flow_rate": 20000,
                    "pressure": 15.5,
                    "neutron_flux": [1.2e13, 1.1e13, 1.3e13, 1.0e13],
                    "power_distribution": [0.95, 1.02, 0.98, 1.05]
                }
                return json.dumps(thermal_data).encode('utf-8')
            
            else:
                raise ValueError(f"Unknown resource URI: {uri}")

        @self.server.list_tools()
        async def handle_list_tools() -> List[Tool]:
            """List available nuclear energy analysis tools"""
            return [
                Tool(
                    name="calculate_reactor_power",
                    description="Calculate nuclear reactor power output based on parameters",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "thermal_power": {
                                "type": "number",
                                "description": "Thermal power in MWt"
                            },
                            "efficiency": {
                                "type": "number", 
                                "description": "Thermal efficiency (0-1)",
                                "minimum": 0,
                                "maximum": 1
                            }
                        },
                        "required": ["thermal_power", "efficiency"]
                    }
                ),
                
                Tool(
                    name="assess_safety_level",
                    description="Assess nuclear facility safety level based on systems status",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "eccs_status": {
                                "type": "string",
                                "enum": ["operational", "degraded", "failed"],
                                "description": "Emergency Core Cooling System status"
                            },
                            "containment_pressure": {
                                "type": "number",
                                "description": "Containment pressure in kPa"
                            },
                            "control_rod_insertion": {
                                "type": "number",
                                "description": "Control rod insertion percentage (0-100)"
                            }
                        },
                        "required": ["eccs_status", "containment_pressure", "control_rod_insertion"]
                    }
                )
            ]

        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Execute nuclear energy analysis tools"""
            if name == "calculate_reactor_power":
                thermal_power = arguments["thermal_power"]
                efficiency = arguments["efficiency"]
                electrical_power = thermal_power * efficiency
                
                result = f"""Nuclear Reactor Power Calculation:
                
Thermal Power Input: {thermal_power} MWt
Thermal Efficiency: {efficiency * 100:.1f}%
Electrical Power Output: {electrical_power:.1f} MWe

Power Conversion Analysis:
- Heat generated in reactor core: {thermal_power} MW
- Steam cycle conversion efficiency: {efficiency * 100:.1f}%
- Net electrical generation: {electrical_power:.1f} MW
- Waste heat rejected: {thermal_power - electrical_power:.1f} MW

Typical reactor efficiencies:
- PWR: 32-34%
- BWR: 33-35%  
- Advanced reactors: 40-45%
"""
                return [TextContent(type="text", text=result)]
                
            elif name == "assess_safety_level":
                eccs_status = arguments["eccs_status"]
                containment_pressure = arguments["containment_pressure"]
                control_rod_insertion = arguments["control_rod_insertion"]
                
                # Safety assessment logic
                safety_score = 100
                alerts = []
                
                if eccs_status == "failed":
                    safety_score -= 40
                    alerts.append("CRITICAL: ECCS system failure")
                elif eccs_status == "degraded":
                    safety_score -= 20
                    alerts.append("WARNING: ECCS system degraded")
                
                if containment_pressure > 400:  # kPa
                    safety_score -= 30
                    alerts.append("HIGH: Containment overpressure")
                elif containment_pressure > 300:
                    safety_score -= 15
                    alerts.append("MEDIUM: Containment pressure elevated")
                
                if control_rod_insertion < 50:
                    safety_score -= 25
                    alerts.append("ATTENTION: Low control rod insertion")
                
                if safety_score >= 80:
                    level = "NORMAL"
                elif safety_score >= 60:
                    level = "CAUTION" 
                elif safety_score >= 40:
                    level = "ALERT"
                else:
                    level = "EMERGENCY"
                
                result = f"""Nuclear Safety Assessment:

Overall Safety Level: {level}
Safety Score: {safety_score}/100

System Status:
- ECCS Status: {eccs_status.upper()}
- Containment Pressure: {containment_pressure} kPa
- Control Rod Insertion: {control_rod_insertion}%

Active Alerts:
{chr(10).join(f"- {alert}" for alert in alerts) if alerts else "- No active alerts"}

Defense in Depth Status:
- Level 1 (Prevention): {'OK' if safety_score > 80 else 'COMPROMISED'}
- Level 2 (Control): {'OK' if safety_score > 60 else 'COMPROMISED'} 
- Level 3 (Containment): {'OK' if containment_pressure < 400 else 'COMPROMISED'}
- Level 4 (Emergency): {'OK' if eccs_status == 'operational' else 'COMPROMISED'}

Recommendations:
{('- Monitor systems closely' if level == 'CAUTION' else 
  '- Investigate system anomalies immediately' if level == 'ALERT' else
  '- Initiate emergency procedures' if level == 'EMERGENCY' else
  '- Continue normal operations')}
"""
                return [TextContent(type="text", text=result)]
            
            else:
                raise ValueError(f"Unknown tool: {name}")

        @self.server.list_prompts()
        async def handle_list_prompts() -> List[Prompt]:
            """List available nuclear energy prompts"""
            return [
                Prompt(
                    name="reactor_analysis",
                    description="Comprehensive nuclear reactor analysis prompt",
                    arguments=[
                        {
                            "name": "reactor_type",
                            "description": "Type of nuclear reactor (PWR, BWR, etc.)",
                            "required": True
                        },
                        {
                            "name": "analysis_focus", 
                            "description": "Focus area for analysis (safety, efficiency, economics)",
                            "required": False
                        }
                    ]
                ),
                
                Prompt(
                    name="safety_evaluation",
                    description="Nuclear safety system evaluation prompt",
                    arguments=[
                        {
                            "name": "facility_type",
                            "description": "Type of nuclear facility",
                            "required": True
                        },
                        {
                            "name": "incident_scenario",
                            "description": "Hypothetical incident scenario to evaluate",
                            "required": False
                        }
                    ]
                )
            ]

        @self.server.get_prompt()
        async def handle_get_prompt(name: str, arguments: Dict[str, str]) -> str:
            """Generate nuclear energy analysis prompts"""
            if name == "reactor_analysis":
                reactor_type = arguments.get("reactor_type", "PWR")
                analysis_focus = arguments.get("analysis_focus", "general")
                
                reactor_info = self.reactor_data.get(reactor_type.lower(), self.reactor_data["pwr"])
                
                prompt = f"""You are a nuclear engineering expert conducting a comprehensive analysis of a {reactor_info['name']} ({reactor_type}).

Reactor Specifications:
- Type: {reactor_info['type']}
- Thermal Efficiency: {reactor_info['thermal_efficiency']}%
- Coolant: {reactor_info['coolant']}
- Moderator: {reactor_info['moderator']}
- Fuel: {reactor_info['fuel']}
- Operating Pressure: {reactor_info['operating_pressure']}
- Operating Temperature: {reactor_info['operating_temperature']}

Key Advantages:
{chr(10).join(f"- {adv}" for adv in reactor_info['advantages'])}

Key Challenges:
{chr(10).join(f"- {dis}" for dis in reactor_info['disadvantages'])}

Analysis Focus: {analysis_focus.title()}

Please provide a detailed technical analysis covering:
1. Design principles and operational characteristics
2. Safety systems and redundancy measures
3. Performance metrics and efficiency considerations
4. Economic factors and lifecycle costs
5. Environmental impact and waste management
6. Regulatory compliance and licensing requirements
7. Comparison with other reactor technologies
8. Future development potential and improvements

Use technical terminology appropriate for nuclear engineering professionals while ensuring clarity in explanations. Include relevant calculations, diagrams, or data where applicable.
"""
                return prompt
                
            elif name == "safety_evaluation":
                facility_type = arguments.get("facility_type", "nuclear power plant")
                incident_scenario = arguments.get("incident_scenario", "loss of coolant accident")
                
                prompt = f"""You are a nuclear safety engineer evaluating the safety systems and emergency response procedures for a {facility_type}.

Incident Scenario: {incident_scenario.title()}

Available Safety Systems:
{chr(10).join(f"- {system}: {description}" for system, description in self.safety_systems.items())}

Defense in Depth Levels:
1. Prevention of abnormal operation and failures
2. Control of abnormal operation and detection of failures
3. Control of accidents within design basis
4. Control of severe plant conditions  
5. Mitigation of radiological consequences

Please conduct a comprehensive safety evaluation including:

1. **Incident Analysis:**
   - Sequence of events and failure modes
   - Potential consequences and severity assessment
   - Probability of occurrence and risk factors

2. **Safety System Response:**
   - Automatic safety system activation
   - Manual operator actions required
   - System redundancy and backup measures

3. **Defense in Depth Assessment:**
   - Which levels are challenged by this scenario
   - Effectiveness of each barrier
   - Potential for barrier failure

4. **Emergency Procedures:**
   - Immediate response actions
   - Long-term mitigation strategies
   - Coordination with external agencies

5. **Lessons Learned:**
   - Historical precedents or similar events
   - Industry best practices
   - Regulatory requirements and guidelines

6. **Improvement Recommendations:**
   - Design modifications
   - Procedural enhancements
   - Training and preparedness measures

Provide quantitative analysis where possible, including dose calculations, release estimates, and timeline projections. Consider both design basis and beyond design basis scenarios.
"""
                return prompt
            
            else:
                raise ValueError(f"Unknown prompt: {name}")

    async def run(self):
        """Run the nuclear energy MCP server"""
        # Server connection handling would go here
        # This is a simplified version - actual MCP servers need transport layer
        logger.info("Nuclear Energy MCP Server starting...")
        
        # In a real implementation, you'd set up the transport (stdio, websocket, etc.)
        # For now, we'll just keep the server running
        try:
            while True:
                await asyncio.sleep(1)
        except KeyboardInterrupt:
            logger.info("Nuclear Energy MCP Server shutting down...")

async def main():
    """Main entry point for the Nuclear Energy MCP Server"""
    server = NuclearServer()
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())
