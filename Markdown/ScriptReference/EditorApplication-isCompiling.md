---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-isCompiling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-isCompiling.html"
source_sha256: 7ae83116b176ae3e394a9a1b2b0cc70819f5df1c5ffa0fc29d8f2de50dc4734e
---

# [EditorApplication](EditorApplication.md).isCompiling

## Declaration

```csharp
public static bool isCompiling;
```

### Description

Is editor currently compiling scripts? (Read Only)

![](../../StaticFiles/ScriptRefImages/FinishCompiling.png)
  
*Editor Window that tells you if Unity is compiling scripts.*

```csharp
// Small example that shows when scripts are being compiled.

using UnityEditor;
using UnityEngine;

public class isCompilingExample : EditorWindow
{
    [MenuItem("Examples/Is compiling?")]
    static void Init()
    {
        EditorWindow window = GetWindowWithRect(typeof(isCompilingExample), new Rect(0, 0, 200, 200));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.LabelField("Compiling:", EditorApplication.isCompiling ? "Yes" : "No");

        this.Repaint();
    }
}
```
