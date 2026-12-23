---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-assetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-assetBundle.html"
source_sha256: a8dbe8ff23519958ff93c99a83ef2975002a7d7d17b80fbda747f731d7f22f4c
---

**Method group is Obsolete**

# [WWW](WWW.md).assetBundle

## Declaration

```csharp
Obsolete 

public AssetBundle assetBundle;
```

### Description

Streams an AssetBundle that can contain any kind of asset from the project folder.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    IEnumerator Start()
    {
        using (WWW www = new WWW("https://myserver/myBundle.unity3d"))
        {
            yield return www;

            // Get the designated main asset and instantiate it.
            Instantiate(www.assetBundle.mainAsset);
        }
    }
}
```

Additional resources: [AssetBundle](AssetBundle.md) class.
