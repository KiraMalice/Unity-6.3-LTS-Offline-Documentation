---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableObject.CreateInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableObject.CreateInstance.html"
source_sha256: 33b56de9ce39ac2a1057b2c69d05f64f7d83087a6a452ff6665e16dd6e810c37
---

# [ScriptableObject](ScriptableObject.md).CreateInstance

[Switch to Manual](../Manual/class-ScriptableObject.md "Go to ScriptableObject Component in the Manual")

## Declaration

```csharp
public static ScriptableObject CreateInstance(string className);
```

## Declaration

```csharp
public static ScriptableObject CreateInstance(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| className | The type of the ScriptableObject to create, as the name of the type. |
| type | The type of the ScriptableObject to create, as a System.Type instance. |

### Returns

**ScriptableObject**
The created ScriptableObject.

### Description

Creates an instance of a scriptable object.

To easily create a ScriptableObject instance that is bound to a .asset file via the Editor user interface, consider using [CreateAssetMenuAttribute](CreateAssetMenuAttribute.md).

```csharp
using UnityEngine;

public class MyData : ScriptableObject
{
    public int value;
}

public class CreateInstance : MonoBehaviour
{
    void Start()
    {
        ScriptableObject nonGenericInstance = ScriptableObject.CreateInstance(typeof(MyData));
        ((MyData)nonGenericInstance).value = 20;
        Debug.Log("Non-generic instance value: " + ((MyData)nonGenericInstance).value);
    }
}
```

---

## Declaration

```csharp
public static T CreateInstance();
```

### Returns

**T**
The created ScriptableObject.

### Description

Creates an instance of a scriptable object.

To easily create a ScriptableObject instance that is bound to a .asset file via the Editor user interface, consider using [CreateAssetMenuAttribute](CreateAssetMenuAttribute.md).

```csharp
using UnityEngine;

public class MyData : ScriptableObject
{
    public int value;
}

public class CreateInstanceGeneric : MonoBehaviour
{
    void Start()
    {
        MyData genericInstance = ScriptableObject.CreateInstance<MyData>();
        genericInstance.value = 10;
        Debug.Log("Generic instance value: " + genericInstance.value);
    }
}
```
