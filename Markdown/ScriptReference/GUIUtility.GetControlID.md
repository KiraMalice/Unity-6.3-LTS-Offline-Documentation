---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.GetControlID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.GetControlID.html"
source_sha256: 39d3d319da8c0c6bc5a527f93d3b2b50d05a376ab0f19ae8db910d8d996eef92
---

# [GUIUtility](GUIUtility.md).GetControlID

## Declaration

```csharp
public static int GetControlID(FocusType focus);
```

## Declaration

```csharp
public static int GetControlID(FocusType focus,
Rect position);
```

### Description

Get a unique ID for a control.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints a not used ID that can be assigned to a control

    void OnGUI()
    {
        // Gets a ID for a control that cannot receive keyboard focus (A button)
        Debug.Log("Available id: " + GUIUtility.GetControlID(FocusType.Passive));
    }
}
```

---

## Declaration

```csharp
public static int GetControlID(int hint,
FocusType focus);
```

## Declaration

```csharp
public static int GetControlID(int hint,
FocusType focusType,
Rect rect);
```

### Description

Get a unique ID for a control, using an integer as a hint to help ensure correct matching of IDs to controls.

---

## Declaration

```csharp
public static int GetControlID(GUIContent contents,
FocusType focus);
```

## Declaration

```csharp
public static int GetControlID(GUIContent contents,
FocusType focus,
Rect position);
```

### Description

Get a unique ID for a control, using a the label content as a hint to help ensure correct matching of IDs to controls.
