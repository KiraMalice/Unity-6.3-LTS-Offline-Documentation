---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetModificationProcessor.MakeEditable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetModificationProcessor.MakeEditable.html"
source_sha256: a3d6eb059cb328709271b42e91e932234a356f6cbf199d57704f63d5465e0ad9
---

# [AssetModificationProcessor](AssetModificationProcessor.md).MakeEditable(string[],string,List<string>)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| paths | Specifies an array of file paths relative to the project root. |
| prompt | Dialog prompt to show to the user, if a version control operation needs to be done. If `null` (default), no prompt is shown. |
| outNotEditablePaths | Output list of file paths that could not be made editable. |

### Returns

**void**
Returns `true` if all files have been made editable.

### Description

Unity calls this method when one or more files need to be opened for editing.

It must be static if implemented.  
  
Additional resources: [AssetDatabase.MakeEditable](AssetDatabase.MakeEditable.md).

```csharp
using System.Collections.Generic;
using UnityEngine;

class CustomAssetModificationProcessor : UnityEditor.AssetModificationProcessor
{
    static bool MakeEditable(string[] paths, string prompt, List<string> outNotEditablePaths)
    {
        Debug.Log("MakeEditable:");
        foreach (var path in paths)
            Debug.Log(path);
        return true;
    }
}
```
