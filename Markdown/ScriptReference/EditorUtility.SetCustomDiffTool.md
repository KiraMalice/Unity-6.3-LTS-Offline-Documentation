---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.SetCustomDiffTool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.SetCustomDiffTool.html"
source_sha256: 80c7be7b8b02cbfef49f0880757ab36cd001eb357bdd39241928b71098320f38
---

# [EditorUtility](EditorUtility.md).SetCustomDiffTool

## Declaration

```csharp
public static void SetCustomDiffTool(string path,
string twoWayDiff,
string threeWayDiff,
string mergeCommand,
bool forceEnableCustomTool);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Diff tool path. |
| twoWayDiff | Two - way diff command line. |
| threeWayDiff | Three - way diff command line. |
| mergeCommand | Merge command line. |
| forceEnableCustomTool | Sets Custom Tool as current active Revision Control Diff/Merge tool. |

### Description

Set custom diff tool settings.

```csharp
using UnityEditor;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("SetCustomDiffTool/DiffMerge")]
    public static void ExampleSetCustomDiffTool()
    {
        string path = "/Applications/DiffMerge.app/Contents/MacOS/DiffMerge";
        string twoWayDiffCommandLine = "-t1 #LTITLE -t2 #RTITLE #LEFT #RIGHT";
        string threeWayDiffCommandLine = "-t1 #LTITLE -t2 #ATITLE -t3 #RTITLE -ro2 #LEFT #ANCESTOR #RIGHT";
        string mergeArguments = "-m -t1 #LTITLE -t2 #ATITLE -t3 #RTITLE -r #OUTPUT #LEFT #ANCESTOR #RIGHT";

        EditorUtility.SetCustomDiffTool(path, twoWayDiffCommandLine, threeWayDiffCommandLine, mergeArguments);
    }
}
```

For more information about diff tools, see  [Revision Control Diff/Merge](../Manual/preferences-external-tools.md).
