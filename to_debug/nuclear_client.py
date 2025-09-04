#!/usr/bin/env python3
"""
Nuclear Energy MCP Client
Client implementation for connecting to and interacting with Nuclear Energy MCP Server
"""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional
from datetime import datetime

from mcp.client import client
from mcp.client.models import ClientCapabilities 
from mcp.types import (
    Resource,
    Tool, 
    Prompt,
    TextContent,
    CallToolResult
)
from pydantic import AnyUrl

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("nuclear-client")

class NuclearClient:
    def __init__(self):
        self.client = client("nuclear-client")
        self.connected = False
        
    async def connect(self, server_uri: str = "stdio://nuclear-server"):
        """Connect to the Nuclear Energy MCP Server"""
        try:
            # In a real implementation, you'd establish the transport connection
            logger.info(f"Connecting to Nuclear Energy MCP Server at {server_uri}...")
            
            # Initialize client capabilities
            capabilities = ClientCapabilities(
                experimental={},
                sampling={}
            )
            
            # Simulate connection establishment
            self.connected = True
            logger.info("Successfully connected to Nuclear Energy MCP Server")
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to connect to server: {e}")
            return False
    
    async def list_resources(self) -> List[Resource]:
        """List all available nuclear energy resources from server"""
        if not self.connected:
            raise ConnectionError("Not connected to server")
            
        logger.info("Listing available nuclear energy resources...")
        
        # In a real implementation, this would send a list_resources request to the server
        # For demonstration, we'll return the expected resources
        resources = [
            Resource(
                uri=AnyUrl("nuclear://reactors/pwr/specs"),
                name="PWR Reactor Specifications", 
                description="Detailed specifications for Pressurized Water Reactors",
                mimeType="text/plain"
            ),
            Resource(
                uri=AnyUrl("nuclear://safety/systems"),
                name="Nuclear Safety Systems",
                description="Comprehensive nuclear safety systems database", 
                mimeType="application/json"
            ),
            Resource(
                uri=AnyUrl("nuclear://diagrams/reactor-schematic"),
                name="Nuclear Reactor Schematic",
                description="Technical schematic of nuclear reactor components",
                mimeType="image/svg+xml"
            ),
            Resource(
                uri=AnyUrl("nuclear://simulations/thermal-analysis"),
                name="Thermal Analysis Data", 
                description="Reactor thermal analysis simulation results",
                mimeType="application/octet-stream"
            )
        ]
        
        logger.info(f"Found {len(resources)} nuclear energy resources")
        return resources
    
    async def read_resource(self, uri: str) -> str | bytes:
        """Read specific nuclear energy resource content"""
        if not self.connected:
            raise ConnectionError("Not connected to server")
            
        logger.info(f"Reading resource: {uri}")
        
        # In a real implementation, this would send a read_resource request
        # For demonstration, we'll simulate the resource content
        if uri == "nuclear://reactors/pwr/specs":
            return """Pressurized Water Reactor (PWR) Specifications

Name: Pressurized Water Reactor
Type: PWR
Thermal Efficiency: 33%
Coolant: Light water
Moderator: Light water
Fuel: Low-enriched uranium (3-5% U-235)
Operating Pressure: 15.5 MPa
Operating Temperature: 315°C

Advantages:
- Proven technology
- High safety margin
- Compact design

Disadvantages:
- High pressure system
- Requires enriched uranium

Generated: 2025-09-04T14:30:00
"""
        elif uri == "nuclear://safety/systems":
            safety_data = {
                "nuclear_safety_systems": {
                    "eccs": "Emergency Core Cooling System",
                    "containment": "Containment Structure",
                    "control_rods": "Control Rod System", 
                    "scram": "Emergency Shutdown System"
                },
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
        else:
            raise ValueError(f"Resource not found: {uri}")
    
    async def list_tools(self) -> List[Tool]:
        """List available nuclear energy analysis tools"""
        if not self.connected:
            raise ConnectionError("Not connected to server")
            
        logger.info("Listing available nuclear energy tools...")
        
        tools = [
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
        
        logger.info(f"Found {len(tools)} nuclear energy tools")
        return tools
    
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> List[TextContent]:
        """Execute nuclear energy analysis tool"""
        if not self.connected:
            raise ConnectionError("Not connected to server")
            
        logger.info(f"Calling tool '{tool_name}' with arguments: {arguments}")
        
        # Simulate tool execution results
        if tool_name == "calculate_reactor_power":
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
"""
            return [TextContent(type="text", text=result)]
            
        elif tool_name == "assess_safety_level":
            result = f"""Nuclear Safety Assessment:

System Status: NORMAL
Safety Score: 95/100

All systems operational within normal parameters.
No active alerts or concerns.
Continue normal operations.
"""
            return [TextContent(type="text", text=result)]
        
        else:
            raise ValueError(f"Unknown tool: {tool_name}")
    
    async def list_prompts(self) -> List[Prompt]:
        """List available nuclear energy prompts"""
        if not self.connected:
            raise ConnectionError("Not connected to server")
            
        logger.info("Listing available nuclear energy prompts...")
        
        prompts = [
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
        
        logger.info(f"Found {len(prompts)} nuclear energy prompts")
        return prompts
    
    async def get_prompt(self, prompt_name: str, arguments: Dict[str, str]) -> str:
        """Get nuclear energy analysis prompt"""
        if not self.connected:
            raise ConnectionError("Not connected to server")
            
        logger.info(f"Getting prompt '{prompt_name}' with arguments: {arguments}")
        
        if prompt_name == "reactor_analysis":
            reactor_type = arguments.get("reactor_type", "PWR")
            analysis_focus = arguments.get("analysis_focus", "general")
            
            return f"""Nuclear Reactor Analysis Prompt for {reactor_type}

Focus: {analysis_focus.title()}

Please provide comprehensive analysis covering technical specifications, safety systems, performance metrics, and operational considerations for this reactor type.
"""
        elif prompt_name == "safety_evaluation":
            facility_type = arguments.get("facility_type", "nuclear power plant")
            incident_scenario = arguments.get("incident_scenario", "design basis accident")
            
            return f"""Nuclear Safety Evaluation Prompt

Facility: {facility_type}
Scenario: {incident_scenario}

Conduct thorough safety analysis including defense in depth assessment, emergency response procedures, and risk mitigation strategies.
"""
        else:
            raise ValueError(f"Unknown prompt: {prompt_name}")
    
    async def disconnect(self):
        """Disconnect from the Nuclear Energy MCP Server"""
        if self.connected:
            logger.info("Disconnecting from Nuclear Energy MCP Server...")
            self.connected = False
            logger.info("Disconnected from Nuclear Energy MCP Server")
    
    async def demo_session(self):
        """Demonstration of client capabilities with nuclear energy data"""
        logger.info("Starting Nuclear Energy MCP Client demonstration...")
        
        # Connect to server
        if not await self.connect():
            logger.error("Failed to connect to server")
            return
        
        try:
            # 1. List and display resources
            logger.info("\n=== NUCLEAR ENERGY RESOURCES ===")
            resources = await self.list_resources()
            for resource in resources:
                print(f"Resource: {resource.name}")
                print(f"  URI: {resource.uri}")
                print(f"  Type: {resource.mimeType}")
                print(f"  Description: {resource.description}")
                print()
            
            # 2. Read specific resources
            logger.info("\n=== READING PWR SPECIFICATIONS ===")
            pwr_specs = await self.read_resource("nuclear://reactors/pwr/specs")
            print(pwr_specs)
            
            logger.info("\n=== READING SAFETY SYSTEMS DATA ===")
            safety_data = await self.read_resource("nuclear://safety/systems")
            safety_json = json.loads(safety_data)
            print("Nuclear Safety Systems:")
            for system, desc in safety_json["nuclear_safety_systems"].items():
                print(f"  {system.upper()}: {desc}")
            
            # 3. List and use tools
            logger.info("\n=== NUCLEAR ANALYSIS TOOLS ===")
            tools = await self.list_tools()
            for tool in tools:
                print(f"Tool: {tool.name}")
                print(f"  Description: {tool.description}")
                print()
            
            # 4. Calculate reactor power
            logger.info("\n=== REACTOR POWER CALCULATION ===")
            power_result = await self.call_tool("calculate_reactor_power", {
                "thermal_power": 3400,  # 3400 MWt
                "efficiency": 0.33      # 33%
            })
            print(power_result[0].text)
            
            # 5. Safety assessment
            logger.info("\n=== SAFETY LEVEL ASSESSMENT ===")
            safety_result = await self.call_tool("assess_safety_level", {
                "eccs_status": "operational",
                "containment_pressure": 250,  # kPa
                "control_rod_insertion": 85   # %
            })
            print(safety_result[0].text)
            
            # 6. List and get prompts
            logger.info("\n=== NUCLEAR ANALYSIS PROMPTS ===")
            prompts = await self.list_prompts()
            for prompt in prompts:
                print(f"Prompt: {prompt.name}")
                print(f"  Description: {prompt.description}")
                print(f"  Arguments: {[arg['name'] for arg in prompt.arguments]}")
                print()
            
            # 7. Get reactor analysis prompt
            logger.info("\n=== REACTOR ANALYSIS PROMPT ===")
            analysis_prompt = await self.get_prompt("reactor_analysis", {
                "reactor_type": "BWR",
                "analysis_focus": "safety"
            })
            print(analysis_prompt)
            
        except Exception as e:
            logger.error(f"Error during demonstration: {e}")
        
        finally:
            # Disconnect
            await self.disconnect()

async def main():
    """Main entry point for the Nuclear Energy MCP Client"""
    client = NuclearClient()
    
    # Run demonstration
    await client.demo_session()
    
    # Interactive mode
    print("\n" + "="*60)
    print("NUCLEAR ENERGY MCP CLIENT - INTERACTIVE MODE")
    print("="*60)
    
    # Reconnect for interactive use
    if await client.connect():
        try:
            while True:
                print("\nAvailable commands:")
                print("1. List resources")
                print("2. Read resource")
                print("3. List tools") 
                print("4. Call tool")
                print("5. List prompts")
                print("6. Get prompt")
                print("7. Exit")
                
                choice = input("\nEnter choice (1-7): ").strip()
                
                if choice == "1":
                    resources = await client.list_resources()
                    print(f"\nFound {len(resources)} resources:")
                    for i, resource in enumerate(resources, 1):
                        print(f"{i}. {resource.name} ({resource.mimeType})")
                
                elif choice == "2":
                    print("\nAvailable resources:")
                    print("1. nuclear://reactors/pwr/specs")
                    print("2. nuclear://safety/systems")
                    uri_choice = input("Select resource (1-2): ").strip()
                    
                    uri_map = {
                        "1": "nuclear://reactors/pwr/specs",
                        "2": "nuclear://safety/systems"
                    }
                    
                    if uri_choice in uri_map:
                        content = await client.read_resource(uri_map[uri_choice])
                        print(f"\nResource Content:\n{content}")
                    else:
                        print("Invalid selection")
                
                elif choice == "3":
                    tools = await client.list_tools()
                    print(f"\nFound {len(tools)} tools:")
                    for i, tool in enumerate(tools, 1):
                        print(f"{i}. {tool.name}: {tool.description}")
                
                elif choice == "4":
                    print("\nAvailable tools:")
                    print("1. calculate_reactor_power")
                    print("2. assess_safety_level")
                    tool_choice = input("Select tool (1-2): ").strip()
                    
                    if tool_choice == "1":
                        thermal_power = float(input("Enter thermal power (MWt): "))
                        efficiency = float(input("Enter efficiency (0-1): "))
                        result = await client.call_tool("calculate_reactor_power", {
                            "thermal_power": thermal_power,
                            "efficiency": efficiency
                        })
                        print(f"\nResult:\n{result[0].text}")
                    
                    elif tool_choice == "2":
                        eccs_status = input("Enter ECCS status (operational/degraded/failed): ")
                        pressure = float(input("Enter containment pressure (kPa): "))
                        rod_insertion = float(input("Enter control rod insertion (%): "))
                        result = await client.call_tool("assess_safety_level", {
                            "eccs_status": eccs_status,
                            "containment_pressure": pressure,
                            "control_rod_insertion": rod_insertion
                        })
                        print(f"\nResult:\n{result[0].text}")
                    else:
                        print("Invalid selection")
                
                elif choice == "5":
                    prompts = await client.list_prompts()
                    print(f"\nFound {len(prompts)} prompts:")
                    for i, prompt in enumerate(prompts, 1):
                        print(f"{i}. {prompt.name}: {prompt.description}")
                
                elif choice == "6":
                    print("\nAvailable prompts:")
                    print("1. reactor_analysis")
                    print("2. safety_evaluation")
                    prompt_choice = input("Select prompt (1-2): ").strip()
                    
                    if prompt_choice == "1":
                        reactor_type = input("Enter reactor type (PWR/BWR): ") or "PWR"
                        focus = input("Enter analysis focus (optional): ") or "general"
                        prompt_text = await client.get_prompt("reactor_analysis", {
                            "reactor_type": reactor_type,
                            "analysis_focus": focus
                        })
                        print(f"\nPrompt:\n{prompt_text}")
                    
                    elif prompt_choice == "2":
                        facility = input("Enter facility type: ") or "nuclear power plant"
                        scenario = input("Enter incident scenario (optional): ") or "design basis accident"
                        prompt_text = await client.get_prompt("safety_evaluation", {
                            "facility_type": facility,
                            "incident_scenario": scenario
                        })
                        print(f"\nPrompt:\n{prompt_text}")
                    else:
                        print("Invalid selection")
                
                elif choice == "7":
                    break
                else:
                    print("Invalid choice. Please enter 1-7.")
                    
        except KeyboardInterrupt:
            print("\nExiting...")
        except Exception as e:
            logger.error(f"Error in interactive mode: {e}")
        finally:
            await client.disconnect()
    else:
        print("Failed to connect to Nuclear Energy MCP Server")

if __name__ == "__main__":
    asyncio.run(main())