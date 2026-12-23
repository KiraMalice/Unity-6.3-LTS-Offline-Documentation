---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityAPICompatibilityVersionAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityAPICompatibilityVersionAttribute-ctor.html"
source_sha256: 5798c55f420957f9b053dbef2229bbca3c3a3d5b589e2ecf78ac56e90a96ad6e
---

# UnityAPICompatibilityVersionAttribute Constructor

## Declaration

```csharp
public UnityAPICompatibilityVersionAttribute(string version,
bool checkOnlyUnityVersion);
```

### Parameters

| Parameter | Description |
| --- | --- |
| version | Unity version that this assembly is compatible with. |
| checkOnlyUnityVersion | Must be set to true. |

### Description

Initializes a new instance of UnityAPICompatibilityVersionAttribute.

Use this overload during the development cycle to avoid the AssemblyUpdater check that is performed on game code built outside of Unity and imported as assemblies. You can also avoid this check by passing disable-assembly-updater as a command line argument (see the Unity Manual for more details).

---

## Declaration

```csharp
Obsolete 


public UnityAPICompatibilityVersionAttribute(string version);
```

### Parameters

| Parameter | Description |
| --- | --- |
| version | Unity version that this assembly is compatible with. |

### Description

Initializes a new instance of UnityAPICompatibilityVersionAttribute. This overload has been deprecated.

---

## Declaration

```csharp
public UnityAPICompatibilityVersionAttribute(string version,
string[] configurationAssembliesHashes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| version | Unity version that this assembly is compatible with. |
| configurationAssembliesHashes | A comma-separated list comprised of the assembly name and attribute hash pairs. For example, assemblyname:hash,assemblyname:hash. |

### Description

Initializes a new instance of UnityAPICompatibilityVersionAttribute. This constructor is used by internal tooling.
