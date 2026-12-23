---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.SetCameraAnimateMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.SetCameraAnimateMaterials.html"
source_sha256: a2407ad84b229cc981696b1bc66b99f18d5936db62da1bc87f9341a777852301
---

# [EditorUtility](EditorUtility.md).SetCameraAnimateMaterials

## Declaration

```csharp
public static void SetCameraAnimateMaterials(Camera camera,
bool animate);
```

### Description

Sets this camera to allow animation of materials in the Editor.

If enabled, any rendered objects take global time into consideration. This means that any custom previews or Scene view cameras can update in the Editor when not in Play Mode.  
  
Additional resources: [EditorUtility.SetCameraAnimateMaterialsTime](EditorUtility.SetCameraAnimateMaterialsTime.md).
