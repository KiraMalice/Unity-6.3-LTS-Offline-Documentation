---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.LoadAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.LoadAsync.html"
source_sha256: 4ff307159f4a7931e8c90017bb098219112b7d7d22a9f06f5f7ba60f41b51536
---

# [Resources](Resources.md).LoadAsync

## Declaration

```csharp
public static ResourceRequest LoadAsync(string path);
```

## Declaration

```csharp
public static ResourceRequest LoadAsync(string path,
Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Pathname of the target folder. If you use an empty string, Unity loads the first object of the type specified that it finds in the Resources folder. |
| systemTypeInstance | Type filter for objects returned. |

### Description

Asynchronously loads an asset stored at `path` in a Resources folder.

Returns a ResourceRequest, from which the asset can be retrieved once the loading operation is completed.
Only objects of type will be returned if this parameter is supplied.
The path is relative to any Resources folder inside the Assets folder of your project, extensions must be omitted.  
  
**Note:** All asset names and paths in Unity use forward slashes. Paths using backslashes will **not** work.

---

## Declaration

```csharp
public static ResourceRequest LoadAsync(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Pathname of the target folder. If you use an empty string, Unity loads the first object of the type specified that it finds in the Resources folder. |

### Description

Asynchronously loads an asset stored at `path` in a Resources folder.

Returns a ResourceRequest, from which the asset can be retrieved once the loading operation is completed.
Only objects of type `T` will be returned.
The `path` is relative to any Resources folder inside the Assets folder of your project, extensions must be omitted.  
  
**Note:** All asset names and paths in Unity use forward slashes. Paths using backslashes will **not** work.
