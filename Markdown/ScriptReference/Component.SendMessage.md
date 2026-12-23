---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component.SendMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component.SendMessage.html"
source_sha256: 97d72b61ab347810e55c15614b0365d500c931b1e8c304c8afc80c0bfd774d14
---

# [Component](Component.md).SendMessage

## Declaration

```csharp
public void SendMessage(string methodName);
```

## Declaration

```csharp
public void SendMessage(string methodName,
object value);
```

## Declaration

```csharp
public void SendMessage(string methodName,
object value,
SendMessageOptions options);
```

## Declaration

```csharp
public void SendMessage(string methodName,
SendMessageOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Name of the method to call. |
| value | Optional parameter for the method. |
| options | Should an error be raised if the target object doesn't implement the method for the message? |

### Description

Calls the method named `methodName` on every [MonoBehaviour](MonoBehaviour.md) in this game object.

The receiving method can choose to ignore the argument by having zero arguments.
If options is set to [SendMessageOptions.RequireReceiver](SendMessageOptions.RequireReceiver.md) an error is printed when the message is not picked up by any component.  
  
Note that messages will not be sent to inactive objects (ie, those that have been deactivated in the editor or with the [GameObject.SetActive](GameObject.SetActive.md) function).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        /// Calls the function ApplyDamage with a value of 5
        SendMessage("ApplyDamage", 5.0);
    }

    // Every script attached to the game object
    // that has a ApplyDamage function will be called.
    void ApplyDamage(float damage)
    {
        print(damage);
    }
}
```
