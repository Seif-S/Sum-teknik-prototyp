``` mermaid
---
title: exemple automation sensor machine
---
flowchart TD
subgraph arduino
    start((start))
    stop((stop))
    check[check condition]
    onoffstate{is the machine on}
    condition{is it working as expected}
    alert[(log what part is required and set a deadline)]
end
subgraph motor[electric motor]
    temp[/temp sensor/]
    radar[/radar sensor/]
    vibration[/vibration sensor/]
end
start --> check
check --> onoffstate -- yes --> motor --> condition
onoffstate -- no --> stop
condition -- no --> alert
condition -- yes --> check
alert --> check
```
