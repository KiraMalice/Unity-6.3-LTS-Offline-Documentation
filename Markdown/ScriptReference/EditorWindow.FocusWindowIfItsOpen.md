---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.FocusWindowIfItsOpen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.FocusWindowIfItsOpen.html"
source_sha256: e78c330e351893495dc2e910eb6c4b0dda3bb2ae37ae313b755cfb7df37e0667
---

# [EditorWindow](EditorWindow.md).FocusWindowIfItsOpen

## Declaration

```csharp
public static void FocusWindowIfItsOpen(Type t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| windowType | The type of the window. Must derive from EditorWindow. |

### Description

Focuses the first found EditorWindow of specified type if it is open.

If there is no open window of such type, nothing happens.

---

## Declaration

```csharp
public static void FocusWindowIfItsOpen();
```

### Parameters

| Parameter | Description |
| --- | --- |
| T | The type of the window. Must derive from EditorWindow. |

### Description

Focuses the first found EditorWindow of type `T` if it is open.

If there is no open window of such type, nothing happens.
