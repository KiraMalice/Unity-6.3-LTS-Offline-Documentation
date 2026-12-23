---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ILogger.Log.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ILogger.Log.html"
source_sha256: 999e3b0f4393f4f99666b9c547911e43db7ce91d4041694cbc8883c4638ce609
---

# [ILogger](ILogger.md).Log

## Declaration

```csharp
public void Log(LogType logType,
object message);
```

## Declaration

```csharp
public void Log(LogType logType,
object message,
Object context);
```

## Declaration

```csharp
public void Log(LogType logType,
string tag,
object message);
```

## Declaration

```csharp
public void Log(LogType logType,
string tag,
object message,
Object context);
```

## Declaration

```csharp
public void Log(object message);
```

## Declaration

```csharp
public void Log(string tag,
object message);
```

## Declaration

```csharp
public void Log(string tag,
object message,
Object context);
```

### Description

Logs `message` to the Unity Console using default logger.

Additional resources: [Logger.Log](Logger.Log.md).
