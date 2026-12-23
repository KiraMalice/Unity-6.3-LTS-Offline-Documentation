---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component.BroadcastMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component.BroadcastMessage.html"
source_sha256: e43068f2a42337ffc148ce230bac1128a638b92e36eb755b49e34791823868e3
---

# [Component](Component.md).BroadcastMessage

## Declaration

```csharp
public void BroadcastMessage(string methodName,
object parameter = null,
SendMessageOptions options = SendMessageOptions.RequireReceiver);
```

## Declaration

```csharp
public void BroadcastMessage(string methodName,
SendMessageOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Name of the method to call. |
| parameter | Optional parameter to pass to the method (can be any value). |
| options | Should an error be raised if the method does not exist for a given target object? |

### Description

Calls the method named `methodName` on every [MonoBehaviour](MonoBehaviour.md) in this game object or any of its children.

The receiving method can choose to ignore `parameter` by having zero arguments.
if options is set to [SendMessageOptions.RequireReceiver](SendMessageOptions.RequireReceiver.md) an error is printed when the message is not picked up by any component.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        /// Calls the function ApplyDamage with a value of 5
        BroadcastMessage("ApplyDamage", 5.0);
    }

    // Every script attached to the game object and all its children
    // that has a ApplyDamage function will be called.
    void ApplyDamage(float damage)
    {
        print(damage);
    }
}
```
