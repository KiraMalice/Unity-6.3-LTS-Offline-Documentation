---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.LoadFromFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.LoadFromFile.html"
source_sha256: 779b4d97936db2a1f2a6cc2e6fb1b83f81291bba8239eefbfd13e592e914b69b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).LoadFromFile

## Declaration

```csharp
public bool LoadFromFile(string filePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filePath | Location of the GraphicsStateCollection file. |

### Returns

**bool**
True if the collection was successfully loaded, false otherwise.

### Description

Load the GraphicsStateCollection at the given path.

The file extension of GraphicsStateCollection is \*.graphicsstate.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class LoadFromFileExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;
    public string filePath;

    void Start()
    {
        graphicsStateCollection = new GraphicsStateCollection();
        if (graphicsStateCollection.LoadFromFile(filePath))
        {
            Debug.Log("graphicsStateCollection contains " + graphicsStateCollection.totalGraphicsStateCount + " graphics states.");
        }
    }
}
```

Additional resources: [SaveToFile](Experimental.Rendering.GraphicsStateCollection.SaveToFile.md).
