# Part 2: solution setup, sweep, far-field sphere, solve and export for design ESC_Cable_EMI
import ScriptEnv
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
OUT = r"C:\Users\lenovo\OneDrive\Documents\Ansoft\UAV_FC_EMI_Results"
oProject = oDesktop.SetActiveProject("UAV_FC_Icepak")
oDesign = oProject.SetActiveDesign("ESC_Cable_EMI")
def msg(t):
    oDesktop.AddMessage("UAV_FC_Icepak", "ESC_Cable_EMI", 0, t)

oA = oDesign.GetModule("AnalysisSetup")
SN = list(oA.GetSetups())[0]
msg("Existing setup: %s" % SN)
for v in [["NAME:" + SN, "Frequency:=", "1GHz", "MaxDeltaS:=", 0.02, "MaximumPasses:=", 12, "MinimumPasses:=", 1, "MinimumConvergedPasses:=", 1, "PercentRefinement:=", 30],
          ["NAME:" + SN, "Frequency:=", "1GHz"]]:
    try:
        oA.EditSetup(SN, v); msg("Setup edited"); break
    except Exception as e:
        msg("EditSetup variant failed: %s" % e)
sweeps = [
    ["NAME:Sweep1", "IsEnabled:=", True, "RangeType:=", "LinearStep", "RangeStart:=", "30MHz",
     "RangeEnd:=", "1000MHz", "RangeStep:=", "10MHz", "Type:=", "Discrete", "SaveFields:=", False,
     "SaveRadFields:=", True],
    ["NAME:Sweep1", "IsEnabled:=", True, "RangeType:=", "LinearStep", "RangeStart:=", "30MHz",
     "RangeEnd:=", "1000MHz", "RangeStep:=", "10MHz", "Type:=", "Discrete", "SaveFields:=", True],
]
for s in sweeps:
    try:
        oA.InsertFrequencySweep(SN, s); msg("Sweep1 created"); break
    except Exception as e:
        msg("Sweep variant failed: %s" % e)

oR = oDesign.GetModule("RadField")
try:
    oR.InsertInfiniteSphereSetup(["NAME:Sphere", "UseCustomRadiationSurface:=", False, "CSDefinition:=", "Theta-Phi",
                                  "Polarization:=", "Linear", "ThetaStart:=", "0deg", "ThetaStop:=", "180deg",
                                  "ThetaStep:=", "5deg", "PhiStart:=", "0deg", "PhiStop:=", "360deg",
                                  "PhiStep:=", "5deg", "UseLocalCS:=", False])
    msg("Sphere created")
except Exception as e:
    msg("Sphere failed: %s" % e)
oProject.Save()
oDesign.Analyze(SN)
oProject.Save()
msg("Solve finished")

oRep = oDesign.GetModule("ReportSetup")
try:
    oRep.CreateReport("Antenna_vs_Freq", "Antenna Parameters", "Rectangular Plot", SN + " : Sweep1",
                      ["Context:=", "Sphere"], ["Freq:=", ["All"]],
                      ["X Component:=", "Freq", "Y Component:=", ["MaxU", "AcceptedPower", "RadiatedPower", "PeakDirectivity"]])
    oRep.ExportToFile("Antenna_vs_Freq", OUT + r"\HFSS_ESC_cable_antenna_vs_freq.csv")
    msg("Antenna report exported")
except Exception as e:
    msg("Antenna report failed: %s" % e)
try:
    oRep.CreateReport("S11", "Modal Solution Data", "Rectangular Plot", SN + " : Sweep1", ["Domain:=", "Sweep"],
                      ["Freq:=", ["All"]], ["X Component:=", "Freq", "Y Component:=", ["dB(S(Port_ESP32,Port_ESP32))"]])
    oRep.ExportToFile("S11", OUT + r"\HFSS_ESC_cable_S11.csv")
    msg("S11 exported")
except Exception as e:
    msg("S11 report failed: %s" % e)
oProject.Save()
