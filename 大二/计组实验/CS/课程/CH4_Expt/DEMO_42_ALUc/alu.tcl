# Copyright (C) 1991-2009 Altera Corporation
# Your use of Altera Corporation's design tools, logic functions 
# and other software and tools, and its AMPP partner logic 
# functions, and any output files from any of the foregoing 
# (including device programming or simulation files), and any 
# associated documentation or information are expressly subject 
# to the terms and conditions of the Altera Program License 
# Subscription Agreement, Altera MegaCore Function License 
# Agreement, or other applicable license agreement, including, 
# without limitation, that your use is for the sole purpose of 
# programming logic devices manufactured by Altera and sold by 
# Altera or its authorized distributors.  Please refer to the 
# applicable agreement for further details.

# Quartus II: Generate Tcl File for Project
# File: alu.tcl
# Generated on: Fri Nov 17 09:52:48 2017

# Load Quartus II Tcl Project package
package require ::quartus::project

set need_to_close_project 0
set make_assignments 1

# Check that the right project is open
if {[is_project_open]} {
	if {[string compare $quartus(project) "alu"]} {
		puts "Project alu is not open"
		set make_assignments 0
	}
} else {
	# Only open if not already open
	if {[project_exists alu]} {
		project_open -revision alu alu
	} else {
		project_new -revision alu alu
	}
	set need_to_close_project 1
}

# Make assignments
if {$make_assignments} {
	set_global_assignment -name ORIGINAL_QUARTUS_VERSION 4.1
	set_global_assignment -name PROJECT_CREATION_TIME_DATE "16:30:40  DECEMBER 09, 2004"
	set_global_assignment -name LAST_QUARTUS_VERSION 9.0
	set_global_assignment -name GDF_FILE alu.gdf
	set_global_assignment -name BDF_FILE alu.bdf
	set_global_assignment -name CUT_OFF_READ_DURING_WRITE_PATHS OFF
	set_global_assignment -name DEVICE_FILTER_PIN_COUNT 240
	set_global_assignment -name FAMILY "Cyclone III"
	set_global_assignment -name AUTO_LCELL_INSERTION ON
	set_global_assignment -name DEVICE EP3C40Q240C8
	set_global_assignment -name AUTO_RESTART_CONFIGURATION OFF
	set_global_assignment -name OPTIMIZE_HOLD_TIMING OFF
	set_global_assignment -name FITTER_EFFORT "STANDARD FIT"
	set_global_assignment -name MAX7000B_VCCIO_IOBANK1 3.3V
	set_global_assignment -name MAX7000B_VCCIO_IOBANK2 3.3V
	set_global_assignment -name EXCLUDE_TPD_PATHS_LESS_THAN "0 ns"
	set_global_assignment -name START_TIME "0 ns"
	set_global_assignment -name GLITCH_INTERVAL "0 ns"
	set_global_assignment -name END_TIME "55 us"
	set_global_assignment -name LOGICLOCK_INCREMENTAL_COMPILE_ASSIGNMENT OFF
	set_global_assignment -name LL_ROOT_REGION ON -section_id "Root Region"
	set_global_assignment -name LL_MEMBER_STATE LOCKED -section_id "Root Region"
	set_global_assignment -name MIN_CORE_JUNCTION_TEMP 0
	set_global_assignment -name MAX_CORE_JUNCTION_TEMP 85
	set_global_assignment -name NOMINAL_CORE_SUPPLY_VOLTAGE 1.2V
	set_global_assignment -name USE_CONFIGURATION_DEVICE ON
	set_global_assignment -name TIMEQUEST_MULTICORNER_ANALYSIS ON
	set_global_assignment -name TIMEQUEST_DO_CCPP_REMOVAL ON
	set_global_assignment -name RESERVE_ALL_UNUSED_PINS_WEAK_PULLUP "AS OUTPUT DRIVING GROUND"
	set_global_assignment -name MISC_FILE "H:/xian_Electronics_Department/CH4_Expt/CH4_Expt/DEMO_41_ALU/alu.dpf"
	set_location_assignment PIN_22 -to A0_B1
	set_location_assignment PIN_56 -to A[0]
	set_location_assignment PIN_57 -to A[1]
	set_location_assignment PIN_63 -to A[2]
	set_location_assignment PIN_68 -to A[3]
	set_location_assignment PIN_69 -to A[4]
	set_location_assignment PIN_70 -to A[5]
	set_location_assignment PIN_73 -to A[6]
	set_location_assignment PIN_76 -to A[7]
	set_location_assignment PIN_78 -to B[0]
	set_location_assignment PIN_80 -to B[1]
	set_location_assignment PIN_112 -to B[2]
	set_location_assignment PIN_113 -to B[3]
	set_location_assignment PIN_114 -to B[4]
	set_location_assignment PIN_117 -to B[5]
	set_location_assignment PIN_118 -to B[6]
	set_location_assignment PIN_126 -to B[7]
	set_location_assignment PIN_41 -to CN
	set_location_assignment PIN_139 -to CN4
	set_location_assignment PIN_127 -to F[0]
	set_location_assignment PIN_128 -to F[1]
	set_location_assignment PIN_131 -to F[2]
	set_location_assignment PIN_132 -to F[3]
	set_location_assignment PIN_133 -to F[4]
	set_location_assignment PIN_134 -to F[5]
	set_location_assignment PIN_135 -to F[6]
	set_location_assignment PIN_137 -to F[7]
	set_location_assignment PIN_44 -to IN[0]
	set_location_assignment PIN_45 -to IN[1]
	set_location_assignment PIN_46 -to IN[2]
	set_location_assignment PIN_49 -to IN[3]
	set_location_assignment PIN_50 -to IN[4]
	set_location_assignment PIN_51 -to IN[5]
	set_location_assignment PIN_52 -to IN[6]
	set_location_assignment PIN_55 -to IN[7]
	set_location_assignment PIN_43 -to M
	set_location_assignment PIN_39 -to Sclk
	set_location_assignment PIN_145 -to S[0]
	set_location_assignment PIN_146 -to S[1]
	set_location_assignment PIN_159 -to S[2]
	set_location_assignment PIN_160 -to S[3]

	# Commit assignments
	export_assignments

	# Close project
	if {$need_to_close_project} {
		project_close
	}
}
