---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.GetScriptableObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.GetScriptableObjects.html"
source_sha256: 95e51e7e18b7653b287344bbfcf6db82c7a8772ec86b3df45f890723b99fa4dc
---

# [Sprite](Sprite.md).GetScriptableObjects

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public uint GetScriptableObjects(ScriptableObject[] scriptableObjects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scriptableObjects | The array of [ScriptableObject](ScriptableObject.md) to contain the ScriptableObjects referenced by the sprite. |

### Returns

**uint**
Returns the number of ScriptableObjects retrieved.

### Description

Retrieves an array of [ScriptableObject](ScriptableObject.md) referenced by the sprite.

If the size of the arrays passed in as parameters are less than the number of [ScriptableObject](ScriptableObject.md) referenced by the sprite, the arrays will not be resized and the results will be limited.  
  
If the size of the arrays passed in as parameters are bigger than the number of [ScriptableObject](ScriptableObject.md) referenced by the sprite, the number of elements used in the array will be indicated by the return value of the method.  
  
The following is an example usage of adding, getting and removing ScriptableObjects reference to a sprite.

```csharp
using UnityEngine;

/*
 * Creates a custom ScriptableObject and attaches it
 * to a Sprite. The ScriptableObject is then removed after
 * the first Update loop so that the messages are only printed once.
 */

// A custom ScriptableObject to hold any custom data.
public class MyScriptableObject : ScriptableObject
{
    public string myCustomData;
}

public class Sample : MonoBehaviour
{
    Sprite m_Sprite;
    void Start()
    {
        var customData = ScriptableObject.CreateInstance<MyScriptableObject>();
        customData.myCustomData = "My Data";
        var texture = Texture2D.whiteTexture;
        m_Sprite = Sprite.Create(texture, new Rect(0, 0, texture.width, texture.height), Vector2.zero, texture.width);
        var spriteRenderer = gameObject.AddComponent<SpriteRenderer>();
        m_Sprite.AddScriptableObject(customData);
        spriteRenderer.sprite = m_Sprite;
    }

    void Update()
    {
        var scriptableObjectCount = m_Sprite.GetScriptableObjectsCount();
        if (scriptableObjectCount > 0)
        {
            var scriptableObjects = new ScriptableObject[scriptableObjectCount];
            var retrieveCount = m_Sprite.GetScriptableObjects(scriptableObjects);
            //This will print 1 since there is 1 ScriptableObject reference.
            print(retrieveCount);
            var myScriptableObject = scriptableObjects[0] as MyScriptableObject;
            // This will print "My Data"
            print(myScriptableObject.myCustomData);

            // Removing the ScriptableObject reference so that the prints
            // above no longer executes.
            m_Sprite.RemoveScriptableObjectAt(scriptableObjectCount - 1);
        }
    }
}
```
