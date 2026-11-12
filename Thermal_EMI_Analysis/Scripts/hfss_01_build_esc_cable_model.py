# AEDT IronPython script: HFSS radiated-emission model of ESC1 signal trace + 150 mm ESC cable
# Builds design "ESC_Cable_EMI" inside UAV_FC_Icepak.aedt, solves 30 MHz - 1 GHz, exports far-field data.
import ScriptEnv
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()
PROJ = r"C:\Users\lenovo\OneDrive\Documents\Ansoft\UAV_FC_Icepak.aedt"
OUT = r"C:\Users\lenovo\OneDrive\Documents\Ansoft\UAV_FC_EMI_Results"

oProject = oDesktop.OpenProject(PROJ)
names = list(oProject.GetChildNames())
if "ESC_Cable_EMI" in names:
    oProject.DeleteDesign("ESC_Cable_EMI")
oProject.InsertDesign("HFSS", "ESC_Cable_EMI", "HFSS Modal Network", "")
oDesign = oProject.SetActiveDesign("ESC_Cable_EMI")
oDesign.SetSolutionType("HFSS Modal Network", ["NAME:Options", "EnableAutoOpen:=", True, "BoundaryType:=", "Radiation"])
oEditor = oDesign.SetActiveEditor("3D Modeler")
oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

def attrs(name, mat, solve_inside, color):
    return ["NAME:Attributes", "Name:=", name, "Flags:=", "", "Color:=", color, "Transparency:=", 0,
            "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"%s\"" % mat,
            "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", solve_inside, "IsMaterialEditable:=", True,
            "UseMaterialAppearance:=", False, "IsLightweight:=", False]

def mm(v):
    return "%gmm" % v

def box(name, x, y, z, dx, dy, dz, mat, si, color):
    oEditor.CreateBox(["NAME:BoxParameters", "XPosition:=", mm(x), "YPosition:=", mm(y), "ZPosition:=", mm(z),
                       "XSize:=", mm(dx), "YSize:=", mm(dy), "ZSize:=", mm(dz)], attrs(name, mat, si, color))

def rect(name, x, y, z, w, h, axis):
    oEditor.CreateRectangle(["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", mm(x), "YStart:=", mm(y),
                             "ZStart:=", mm(z), "Width:=", mm(w), "Height:=", mm(h), "WhichAxis:=", axis],
                            attrs(name, "vacuum", True, "(255 128 0)"))

# Board: GND reference plane (In2/In1 equivalent) + 0.1 mm FR4 prepreg under the B.Cu trace
rect("GND", 0, 0, 0, 100, 100, "Z")
box("Substrate", 0, 0, 0, 100, 100, 0.1, "FR4_epoxy", True, "(0 128 0)")
# ESC1 route (U1.31 at x=58.75 -> J6.1 at x=97, y=33), on the outer layer 0.1 mm above the plane
rect("Trace", 58.75, 24.07, 0.1, 38.35, 0.2, "Z")
rect("Trace2", 96.9, 24.07, 0.1, 0.2, 8.93, "Z")
oEditor.Unite(["NAME:Selections", "Selections:=", "Trace,Trace2"], ["NAME:UniteParameters", "KeepOriginals:=", False])
# J6 header pins + 150 mm two-wire ESC lead (signal + ground), wires 1 mm above board
box("SigPin", 96.85, 32.85, 0.1, 0.3, 0.3, 0.9, "pec", False, "(255 0 0)")
box("SigWire", 96.85, 32.85, 1.0, 150.15, 0.3, 0.3, "pec", False, "(255 0 0)")
box("GndPin", 96.85, 35.24, 0.0, 0.3, 0.3, 1.0, "pec", False, "(0 0 0)")
box("GndWire", 96.85, 35.24, 1.0, 150.15, 0.3, 0.3, "pec", False, "(0 0 0)")
oEditor.Unite(["NAME:Selections", "Selections:=", "SigPin,SigWire"], ["NAME:UniteParameters", "KeepOriginals:=", False])
oEditor.Unite(["NAME:Selections", "Selections:=", "GndPin,GndWire"], ["NAME:UniteParameters", "KeepOriginals:=", False])
oEditor.Subtract(["NAME:Selections", "Blank Parts:=", "Substrate", "Tool Parts:=", "SigPin,GndPin"],
                 ["NAME:SubtractParameters", "KeepOriginals:=", True])
# Lumped port at the ESP32 end: vertical sheet between plane and trace
rect("PortSheet", 58.75, 24.07, 0, 0.2, 0.1, "X")

oB = oDesign.GetModule("BoundarySetup")
oB.AssignPerfectE(["NAME:PerfE_Copper", "Objects:=", ["GND", "Trace"], "InfGroundPlane:=", False])
oB.AssignLumpedPort(["NAME:Port_ESP32", "Objects:=", ["PortSheet"], "DoDeembed:=", False,
                     "RenormalizeAllTerminals:=", True,
                     ["NAME:Modes", ["NAME:Mode1", "ModeNum:=", 1, "UseIntLine:=", True,
                                     ["NAME:IntLine", "Start:=", ["58.75mm", "24.17mm", "0mm"], "End:=", ["58.75mm", "24.17mm", "0.1mm"]],
                                     "AlignmentGroup:=", 0, "CharImp:=", "Zpi", "RenormImp:=", "50ohm"]],
                     "ShowReporterFilter:=", False, "ReporterFilter:=", [True], "Impedance:=", "50ohm"])

oA = oDesign.GetModule("AnalysisSetup")
oA.InsertSetup("HfssDriven", ["NAME:Setup1", "SolveType:=", "Single", "Frequency:=", "1GHz", "MaxDeltaS:=", 0.02,
                              "UseMatrixConv:=", False, "MaximumPasses:=", 12, "MinimumPasses:=", 2,
                              "MinimumConvergedPasses:=", 1, "PercentRefinement:=", 30, "IsEnabled:=", True,
                              "BasisOrder:=", 1, "DoLambdaRefine:=", True, "DoMaterialLambda:=", True,
                              "SetLambdaTarget:=", False, "Target:=", 0.3333, "UseMaxTetIncrease:=", False,
                              "PortAccuracy:=", 2, "UseABCOnPort:=", False, "SetPortMinMaxTri:=", False,
                              "UseDomains:=", False, "UseIterativeSolver:=", False, "SaveRadFieldsOnly:=", False,
                              "SaveAnyFields:=", True])
oA.InsertFrequencySweep("Setup1", ["NAME:Sweep1", "IsEnabled:=", True, "RangeType:=", "LinearStep",
                                   "RangeStart:=", "30MHz", "RangeEnd:=", "1000MHz", "RangeStep:=", "10MHz",
                                   "Type:=", "Discrete", "SaveFields:=", False, "SaveRadFields:=", True])

oR = oDesign.GetModule("RadField")
oR.InsertInfiniteSphereSetup(["NAME:Sphere", "UseCustomRadiationSurface:=", False, "CSDefinition:=", "Theta-Phi",
                              "Polarization:=", "Linear", "ThetaStart:=", "0deg", "ThetaStop:=", "180deg",
                              "ThetaStep:=", "5deg", "PhiStart:=", "0deg", "PhiStop:=", "360deg", "PhiStep:=", "5deg",
                              "UseLocalCS:=", False])
oProject.Save()
oDesign.Analyze("Setup1")
oProject.Save()

oRep = oDesign.GetModule("ReportSetup")
oRep.CreateReport("Antenna_vs_Freq", "Antenna Parameters", "Rectangular Plot", "Setup1 : Sweep1",
                  ["Context:=", "Sphere"], ["Freq:=", ["All"]],
                  ["X Component:=", "Freq", "Y Component:=", ["MaxU", "AcceptedPower", "RadiatedPower", "PeakDirectivity"]])
oRep.ExportToFile("Antenna_vs_Freq", OUT + r"\HFSS_ESC_cable_antenna_vs_freq.csv")
oRep.CreateReport("S11", "Modal Solution Data", "Rectangular Plot", "Setup1 : Sweep1", ["Domain:=", "Sweep"],
                  ["Freq:=", ["All"]], ["X Component:=", "Freq", "Y Component:=", ["dB(S(Port_ESP32,Port_ESP32))"]])
oRep.ExportToFile("S11", OUT + r"\HFSS_ESC_cable_S11.csv")
oProject.Save()
