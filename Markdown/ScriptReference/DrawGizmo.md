---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DrawGizmo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DrawGizmo.html"
source_sha256: 25b6741fdc7f7807a4e67898260fd91f88d8e7e72ff69ae3fb21ad21eae7fd7c
---

# DrawGizmo

class in
UnityEditor

## Declaration

```csharp

```

### Description

The DrawGizmo attribute allows you to supply a gizmo renderer for any [Component](Component.md).

The renderer function must be static, and take two parameters: the object
for which the gizmo is being drawn, and a [GizmoType](GizmoType.md) parameter which indicates the context in which the gizmo is being drawn.  
  
 The renderer function can be defined in any class, including editor scripts. This
allows you to keep your gizmo-drawing code out of your component scripts so that it
is not included in builds.  
  
Additional resources: [GizmoType](GizmoType.md).

```csharp
using UnityEngine;
using UnityEditor;

public class MyScript : MonoBehaviour
{
}

// The icon has to be stored in Assets/Gizmos

public class MyScriptGizmoDrawer
{
    [DrawGizmo(GizmoType.Selected | GizmoType.Active)]
    static void DrawGizmoForMyScript(MyScript scr, GizmoType gizmoType)
    {
        Vector3 position = scr.transform.position;

        if (Vector3.Distance(position, Camera.current.transform.position) > 10f)
            Gizmos.DrawIcon(position, "MyScript Gizmo.tiff");
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [DrawGizmo](DrawGizmo-ctor.md) | Defines when the gizmo should be invoked for drawing. |
