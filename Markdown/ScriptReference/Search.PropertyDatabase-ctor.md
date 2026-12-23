---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase-ctor.html"
source_sha256: e7f431529d418dc0d0417d39b30cf273ef0e0bd80f375bed03c6da91d59beac5
---

# PropertyDatabase Constructor

## Declaration

```csharp
public PropertyDatabase(string filePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filePath | Path to the backing file. |

### Description

Constructs a new instance of a [PropertyDatabase](Search.PropertyDatabase.md).

If **filePath** does not exist, the file will be created automatically. The [PropertyDatabase](Search.PropertyDatabase.md) will not update the backing file automatically, you will have to trigger the update manually with [PropertyDatabase.TriggerBackgroundUpdate](Search.PropertyDatabase.TriggerBackgroundUpdate.md).
If another [PropertyDatabase](Search.PropertyDatabase.md) is already opened on the same file, the [PropertyDatabase](Search.PropertyDatabase.md) will not be opened and will be invalid. See [valid](Search.PropertyDatabase-valid.md).

---

## Declaration

```csharp
public PropertyDatabase(string filePath,
bool autoFlush,
double backgroundUpdateDebounceInSeconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filePath | Path to the backing file. |
| autoFlush | Boolean indicating if the backing file will be updated automatically or not. |
| backgroundUpdateDebounceInSeconds | Time between changes for the automatic background update to trigger. |

### Description

Constructs a new instance of a [PropertyDatabase](Search.PropertyDatabase.md).

If **filePath** does not exist, the file will be created automatically. If **autoBackgroundUpdate** is true, the [PropertyDatabase](Search.PropertyDatabase.md) will automatically update the backing file after changes have completed. To prevent updating the file too often when there is a lot of changes, you can specify a delay between changes with **backgroundUpdateDebounceInSeconds** before the update can trigger. For example, with the default value of 5 seconds, a background update will only happen after 5 seconds have passed since the last changes to the [PropertyDatabase](Search.PropertyDatabase.md).
If another [PropertyDatabase](Search.PropertyDatabase.md) is already opened on the same file, the [PropertyDatabase](Search.PropertyDatabase.md) will not be opened and will be invalid. See [valid](Search.PropertyDatabase-valid.md).
