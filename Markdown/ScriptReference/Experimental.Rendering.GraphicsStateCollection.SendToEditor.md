---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.SendToEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.SendToEditor.html"
source_sha256: 046873822240f1f56647c6260fa6716e6b067bb46f27e978080ad6005e1ea169
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).SendToEditor

## Declaration

```csharp
public bool SendToEditor(string fileName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fileName | Name of the GraphicsStateCollection file saved by the Editor. |

### Returns

**bool**
Returns true if successfully sent, false otherwise.

### Description

Send GraphicsStateCollection to the Editor using PlayerConnection.

This method sends serialized GraphicsStateCollection data to a connected Editor instance on-demand.  
  
 The Editor instance will save the GraphicsStateCollection to disk in the open project's Assets folder.
`SendToEditor` requires you to enable **Development Build** and **Autoconnect Profiler** in your project’s Build Profile settings.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using UnityEngine.Networking.PlayerConnection;

public class SendToEditorExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;

    void Start()
    {
        graphicsStateCollection = new GraphicsStateCollection();
        graphicsStateCollection.BeginTrace();
    }

    void OnDestroy()
    {
        graphicsStateCollection.EndTrace();
        if (PlayerConnection.instance.isConnected)
        {
            graphicsStateCollection.SendToEditor("MyCollection");
        }
        else
        {
             Debug.Log("No PlayerConnection found! Collection not sent to Editor.");
        }
    }
}
```

Additional resources: [SaveToFile](Experimental.Rendering.GraphicsStateCollection.SaveToFile.md), [LoadFromFile](Experimental.Rendering.GraphicsStateCollection.LoadFromFile.md).
