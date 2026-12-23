---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.GetComponentCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.GetComponentCount.html"
source_sha256: ca9d1206aa1f412b235d949d9126b176c883c1837b529c02ec2ab898bef1c243
---

# [GameObject](GameObject.md).GetComponentCount

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public int GetComponentCount();
```

### Returns

**int**
The number of components on the GameObject as an Integer value.

### Description

Retrieves the total number of components currently attached to the GameObject.

You can use `GetComponentCount` to iterate through component indices, which is especially convenient if used together with [GameObject.GetComponentAtIndex](GameObject.GetComponentAtIndex.md). For example, you can iterate through the indices to find the index of a particular component you're interested in and then save the index for later use.

```csharp
using UnityEngine;

public class IterateComponents : MonoBehaviour
{
int m_SavedComponentIndex = -1;

    void Start()
    {
        //Iterate through components  on the GameObject
        for (int i = 0; i < gameObject.GetComponentCount(); i++)
        {
            var currComponent = gameObject.GetComponentAtIndex(i);
            
            //Check if it is a Rigidbody component
            if (currComponent.GetType() == typeof(Rigidbody) )
            {
                m_SavedComponentIndex = i;
            }
        }

        Debug.Log(m_SavedComponentIndex != -1 ? $"Found component at index: {m_SavedComponentIndex}" : "Could not find component");
    }
}
```

Additional resources: [GameObject.GetComponentAtIndex](GameObject.GetComponentAtIndex.md)
