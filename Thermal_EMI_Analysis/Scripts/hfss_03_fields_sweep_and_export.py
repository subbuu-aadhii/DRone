# Part 6: re-define Sweep1 with saved fields, re-solve, export far-field antenna parameters
import ScriptEnv
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
OUT = r"C:\Users\lenovo\OneDrive\Documents\Ansoft\UAV_FC_EMI_Results"
oProject = oDesktop.SetActiveProject("UAV_FC_Icepak")
oDesign = oProject.SetActiveDesign("ESC_Cable_EMI")
def msg(t):
    oDesktop.AddMessage("UAV_FC_Icepak", "ESC_Cable_EMI", 0, t)
oA = oDesign.GetModule("AnalysisSetup")
SN = list(oA.GetSetups())[0]
try:
    oA.DeleteSweep(SN, "Sweep1")
except Exception as e:
    msg("DeleteSweep: %s" % e)
ok = False
for s in [["NAME:Sweep2", "IsEnabled:=", True, "RangeType:=", "LinearStep", "RangeStart:=", "30MHz",
           "RangeEnd:=", "1000MHz", "RangeStep:=", "10MHz", "Type:=", "Discrete", "SaveFields:=", True,
           "SaveRadFields:=", True],
          ["NAME:Sweep2", "IsEnabled:=", True, "RangeType:=", "LinearStep", "RangeStart:=", "30MHz",
           "RangeEnd:=", "1000MHz", "RangeStep:=", "10MHz", "Type:=", "Discrete", "SaveFields:=", True]]:
    try:
        oA.InsertFrequencySweep(SN, s); ok = True; msg("Sweep2 (fields saved) created"); break
    except Exception as e:
        msg("Sweep2 variant failed: %s" % e)
oProject.Save()
oDesign.Analyze(SN)
oProject.Save()
msg("Sweep2 solve finished")
oRep = oDesign.GetModule("ReportSetup")
done = []
for rtype in ["Antenna Parameters", "Far Fields"]:
    for q in ["MaxU", "RadiatedPower", "AcceptedPower", "IncidentPower", "PeakDirectivity", "PeakRealizedGain"]:
        name = "AP_" + q
        if q in done:
            continue
        fam = ["Freq:=", ["All"]] if rtype == "Antenna Parameters" else ["Theta:=", ["0deg"], "Phi:=", ["0deg"], "Freq:=", ["All"]]
        for ctx in ["3D", "Sphere"]:
            try:
                oRep.CreateReport(name, rtype, "Rectangular Plot", SN + " : Sweep2", ["Context:=", ctx], fam,
                                  ["X Component:=", "Freq", "Y Component:=", [q]])
                oRep.ExportToFile(name, OUT + "\\HFSS_ESC_" + name + ".csv")
                done.append(q); msg("Exported %s via %s/%s" % (q, rtype, ctx)); break
            except Exception as e:
                try:
                    oRep.DeleteReports([name])
                except Exception:
                    pass
msg("Exported antenna quantities: %s" % done)
oProject.Save()
