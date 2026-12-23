---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles-zTest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles-zTest.html"
source_sha256: 38bc5e1723a85d53fa7e6b9c68f638d9fe1a14b09ee53a4c3f2eb0f4918adf1f
---

# [Handles](Handles.md).zTest

## Declaration

```csharp
public static Rendering.CompareFunction zTest;
```

### Description

zTest of the handles.

Default value is Always.  
  
![](../../StaticFiles/ScriptRefImages/HandleZTest.png)  
*This anchor shows the first downwards collider intersection. Depth pass lines appears green, depth fail, red.*  
  
To use this example, attach this script to the object you wish to display the anchor :

```csharp
using UnityEngine;
using UnityEditor;

[ExecuteInEditMode]
public class SampleAnchor : MonoBehaviour
{
    void OnDrawGizmosSelected()
    {
        Ray ray = new Ray(transform.position, Vector3.down);
        RaycastHit hit;
        if (Physics.Raycast(ray, out hit))
        {
            Handles.color = Color.green;
            Handles.zTest = UnityEngine.Rendering.CompareFunction.LessEqual;
            Handles.DrawLine(transform.position, hit.point);
            Handles.DrawWireDisc(hit.point, hit.normal, 0.5f);

            Handles.color = Color.red;
            Handles.zTest = UnityEngine.Rendering.CompareFunction.Greater;
            Handles.DrawLine(transform.position, hit.point);
            Handles.DrawWireDisc(hit.point, hit.normal, 0.5f);
        }
    }
}
```
