---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.SaveToFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.SaveToFile.html"
source_sha256: 72471a0e2a12796b714ef08e1bb29b0c35faa5b1b2658db353e612fa796bebe5
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).SaveToFile

## Declaration

```csharp
public bool SaveToFile(string filePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filePath | Output location of GraphicsStateCollection serialized data. |

### Returns

**bool**
Returns true if collection successfully saved, false otherwise.

### Description

Save GraphicsStateCollection to disk.

The file extension of GraphicsStateCollection is \*.graphicsstate.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class SaveToFileExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;
    public string filePath;

    void Start()
    {
        graphicsStateCollection = new GraphicsStateCollection();
        graphicsStateCollection.BeginTrace();
    }

    void OnDestroy()
    {
        graphicsStateCollection.EndTrace();
        graphicsStateCollection.SaveToFile(filePath);
    }
}
```

Additional resources: [LoadFromFile](Experimental.Rendering.GraphicsStateCollection.LoadFromFile.md), [SendToEditor](Experimental.Rendering.GraphicsStateCollection.SendToEditor.md).
