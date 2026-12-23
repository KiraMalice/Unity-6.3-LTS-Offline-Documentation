---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ExitGUIException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ExitGUIException.html"
source_sha256: 6ad73034c48b783d51ba4b84e17acc75cc73d1d84f42af6b13dd388ae6c7d236
---

# ExitGUIException

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

An exception that will prevent all subsequent immediate mode GUI functions from evaluating for the remainder of the GUI loop.

If you have exception handling in your [GUI](GUI.md) code, it should not catch this exception type, as Unity's immediate mode GUI system relies on this exception to exit the current [GUI](GUI.md) loop properly in some cases.  
  
If you need to exit the immediate mode GUI loop in your own code, you should call [GUIUtility.ExitGUI](GUIUtility.ExitGUI.md) rather than throwing this exception directly.
