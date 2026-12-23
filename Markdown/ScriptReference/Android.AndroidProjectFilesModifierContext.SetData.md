---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifierContext.SetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifierContext.SetData.html"
source_sha256: 289ba98f6cc4c0b054e2aceed7a59755b0be985cc628f146bdab0103469fe826
---

# [AndroidProjectFilesModifierContext](Android.AndroidProjectFilesModifierContext.md).SetData

## Declaration

```csharp
public void SetData(string key,
string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | Data key. |
| value | Data value as string. |

### Description

Sets data for the OnModifyAndroidProjectFiles callback.

This method is used to set data from the Unity Editor and it is passed to the `OnModifyAndroidProjectFiles` callback.  
  
 If data with the same key already exists, Unity throws an error.

---

## Declaration

```csharp
public void SetData(string key,
T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | Data key. |
| value | Serializable object. |

### Description

Sets data as serializable object.

This method is used to set data from the Unity Editor and it is passed to the `OnModifyAndroidProjectFiles` callback.  
  
 If data with the same key already exists, Unity throws an error.
