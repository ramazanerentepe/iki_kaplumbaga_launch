# İki Kaplumbağa Launch Dosyası (ROS 2 / Python)

> 📚 **Ödev Notu:** Bu proje, Robotiğe Giriş dersi kapsamında verilen **"İki Kaplumbağa Launch Dosyası"** ödevi için eğitim amaçlı hazırlanmıştır. Simülasyon ortamı olarak `turtlesim` kullanılır.

Tek bir komutla iki ayrı `turtlesim` simülatörü açan ve iki kaplumbağayı farklı parametrelerle daire çizdiren bir ROS 2 Humble paketi:

- **`iki_kaplumbaga.launch.py`** launch dosyası
  - **İki simülatör:** `turtlesim_node` düğümünü `kt1` ve `kt2` namespace'leriyle iki kez başlatır.
  - **Hareket düğümleri:** `daire_param` düğümünü her namespace için **farklı parametrelerle** başlatır.
  - **Argümanlar:** Kaplumbağaların doğrusal hızları komut satırından `hiz1` ve `hiz2` argümanlarıyla verilir.
- **`daire_param`** düğümü
  - **Yayıncı:** Göreli `turtle1/cmd_vel` konusuna (`geometry_msgs/msg/Twist`) sabit doğrusal ve açısal hız yayınlayarak kaplumbağaya daire çizdirir. Namespace sayesinde bu konu `/kt1/turtle1/cmd_vel` ve `/kt2/turtle1/cmd_vel` olur.

**Bonus:** Açısal hız ve yayın frekansı `config/kaplumbaga_params.yaml` dosyasından okunur.

## İçindekiler

- [Gereksinimler](#gereksinimler)
- [Derleme](#derleme)
- [Çalıştırma](#çalıştırma)
- [Argümanlar: hiz1 ve hiz2](#argümanlar-hiz1-ve-hiz2)
- [Nasıl Çalışır?](#nasıl-çalışır)
- [Bonus: Parametreler YAML Dosyasından](#bonus-parametreler-yaml-dosyasından)
- [Konuları Dinleme](#konuları-dinleme)
- [rqt_graph](#rqt_graph)
- [Paket Yapısı](#paket-yapısı)

## Gereksinimler

- ROS 2 Humble çalıştıran bir ortam
- `turtlesim` ve `rqt_graph` paketleri
- Python paketleri: `rclpy`, `geometry_msgs`, `launch`, `launch_ros` (ROS 2 ile birlikte gelir)

`turtlesim` veya `rqt_graph` kurulu değilse:

```bash
sudo apt install ros-humble-turtlesim ros-humble-rqt-graph
```

## Derleme

**bash terminal**
```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/ramazanerentepe/iki_kaplumbaga_launch.git
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select launch_py
```
---

**zsh terminal**
```zsh
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/ramazanerentepe/iki_kaplumbaga_launch.git
cd ~/ros2_ws
source /opt/ros/humble/setup.zsh
colcon build --packages-select launch_py
```

Bu komutlar bir çalışma alanı (`ros2_ws`) oluşturur, depoyu `src` klasörüne indirir ve derler. Derleme sırasında `setup.py` içindeki `data_files` satırları sayesinde `launch/` ve `config/` klasörlerindeki dosyalar `install/launch_py/share/launch_py/` altına kopyalanır; `ros2 launch` dosyayı buradan bulur.

Depo adı `iki_kaplumbaga_launch`, paket adı ise `launch_py` olarak kalır; `colcon` paketi `package.xml` içindeki ada göre tanır, bu yüzden derleme ve çalıştırma komutlarında `launch_py` kullanılır. `git clone` depoyu `src/iki_kaplumbaga_launch` klasörüne indirir, bu klasör adı derlemeyi etkilemez.

`colcon build` mutlaka `src` içinde değil, **`ros2_ws` klasöründe** çalıştırılmalıdır; aksi halde `build`, `install` ve `log` klasörleri yanlış yerde oluşur. Derleme sonunda `Summary: 1 package finished` satırı görünüyorsa paket hatasız derlenmiştir.

## Çalıştırma

Ödevdeki önceki örneklerden farklı olarak simülatörleri ve düğümleri ayrı ayrı açmaya gerek yoktur: dört düğümün hepsi **tek bir launch komutuyla** başlar.

**bash terminal**
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```
---

**zsh terminal**
```zsh
source /opt/ros/humble/setup.zsh
source ~/ros2_ws/install/setup.zsh
ros2 launch launch_py iki_kaplumbaga.launch.py
```

> 💡 TurtleSim pencereleri küçük görünüyorsa komutun başına `QT_SCALE_FACTOR=2` eklenerek iki kat büyük açılabilir: `QT_SCALE_FACTOR=2 ros2 launch launch_py iki_kaplumbaga.launch.py`

![launch açılışı](images/launch_acilis.png)

*Şekil 1: Launch komutu çalıştırıldığında aynı anda iki TurtleSim penceresi açılır. Soldaki pencere `kt1`, sağdaki `kt2` simülatörüdür. Her iki kaplumbağa da pencerenin ortasından (x = y ≈ 5.54) başlar; birkaç saniye içinde soldaki büyük, sağdaki küçük bir daire çizer.*

![launch terminal çıktısı](images/launch_terminal.png)

*Şekil 2: Launch komutunun terminal çıktısı. `process started` satırları dört sürecin (`turtlesim_node-1`, `turtlesim_node-2`, `daire_param-3`, `daire_param-4`) başlatıldığını gösterir. `Starting turtlesim with node name /kt1/sim` ve `/kt2/sim` satırları, namespace'lerin düğüm adlarının önüne eklendiğini doğrular. `Warning: Ignoring XDG_SESSION_TYPE=wayland` ve `libGL error` satırları ekran sunucusu ve ekran kartı sürücüsüyle ilgili zararsız uyarılardır; simülasyonu etkilemez.*

![iki kaplumbağa](images/iki_kaplumbaga.png)

*Şekil 3: Varsayılan değerlerle (`hiz1: 2.0`, `hiz2: 1.0`) bir tur sonra iki simülatör. `kt1` (solda) saat yönünün tersine yarıçapı 2.0 olan bir daire, `kt2` (sağda) ise saat yönünde yarıçapı 0.5 olan bir daire çizer. İki kaplumbağa aynı düğüm kodunu (`daire_param`) çalıştırır; farklı davranmalarının tek nedeni farklı parametrelerdir.*

Tüm düğümleri durdurmak için launch terminalinde bir kez **Ctrl+C** yeterlidir.

## Argümanlar: hiz1 ve hiz2

Launch dosyası üç argüman tanımlar. Argümanların listesi ve varsayılan değerleri `--show-args` ile görülebilir:

**bash terminal**
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py --show-args
```
---

**zsh terminal**
```zsh
ros2 launch launch_py iki_kaplumbaga.launch.py --show-args
```

![launch argümanları](images/show_args.png)

*Şekil 4: `--show-args` çıktısı. `hiz1` (varsayılan 2.0) ve `hiz2` (varsayılan 1.0) kaplumbağaların doğrusal hızlarıdır. `params_file` ise bonus kısmındaki YAML dosyasının yoludur; varsayılan olarak paketin kurulum klasöründeki `config/kaplumbaga_params.yaml` dosyasını gösterir.*

| Argüman | Varsayılan | Açıklama |
|---|---|---|
| `hiz1` | 2.0 | `kt1` kaplumbağasının doğrusal hızı (`linear.x`) |
| `hiz2` | 1.0 | `kt2` kaplumbağasının doğrusal hızı (`linear.x`) |
| `params_file` | `config/kaplumbaga_params.yaml` | `daire_param` parametrelerini içeren YAML dosyası |

**Hızları komut satırından vermek için:**

**bash terminal**
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.0 hiz2:=3.0
```
---

**zsh terminal**
```zsh
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.0 hiz2:=3.0
```

> ℹ️ Launch dosyası argümanları `ParameterValue(..., value_type=float)` ile ondalıklı sayıya çevirir. Bu yüzden `hiz1:=3` gibi tam sayı yazılsa da `3.0` olarak iletilir ve tip hatası alınmaz.

![parametreli çalıştırma: terminal](images/parametreli_terminal.png)

*Şekil 5: Launch dosyasının `hiz1:=1.0 hiz2:=3.0` argümanlarıyla çalıştırılması. Pencere başlığında ve ilk satırda argümanlar görünür. Simülatörler aynı şekilde `/kt1/sim` ve `/kt2/sim` adlarıyla başlar; değişen yalnızca `daire_param` düğümlerine giden doğrusal hızdır.*

![parametreli iki kaplumbağa](images/parametreli_iki_kaplumbaga.png)

*Şekil 6: `hiz1:=1.0 hiz2:=3.0` ile iki simülatör. Varsayılan çalıştırmanın tersine bu kez `kt1`'in dairesi küçülmüş (yarıçap 1.0), `kt2`'nin dairesi büyümüştür (yarıçap 1.5). Dönüş yönleri değişmez, çünkü açısal hızlar YAML dosyasından gelir ve argümanlardan etkilenmez.*

<table>
  <tr>
    <th></th>
    <th>Varsayılan<br><code>hiz1: 2.0</code> · <code>hiz2: 1.0</code></th>
    <th>Parametreli<br><code>hiz1: 1.0</code> · <code>hiz2: 3.0</code></th>
  </tr>
  <tr>
    <th>kt1<br><code>acisal_hiz: 1.0</code></th>
    <td><img src="images/kt1_varsayilan.png" alt="kt1 varsayılan" width="300"></td>
    <td><img src="images/kt1_parametreli.png" alt="kt1 parametreli" width="300"></td>
  </tr>
  <tr>
    <th>kt2<br><code>acisal_hiz: -2.0</code></th>
    <td><img src="images/kt2_varsayilan.png" alt="kt2 varsayılan" width="300"></td>
    <td><img src="images/kt2_parametreli.png" alt="kt2 parametreli" width="300"></td>
  </tr>
</table>

*Şekil 7: Varsayılan ve parametreli çalıştırmanın karşılaştırması. `kt1`'in hızı 2.0'dan 1.0'a düşünce dairesi yarı yarıya küçülür (yarıçap 2.0 → 1.0). `kt2`'nin hızı 1.0'dan 3.0'a çıkınca dairesi üç kat büyür (yarıçap 0.5 → 1.5). `kt1` saat yönünün tersine döndüğü için dairesi başlangıç noktasının üstünde, `kt2` saat yönünde döndüğü için altında oluşur.*

## Nasıl Çalışır?

### Düğümler ve Konular

```mermaid
flowchart LR
    L["🚀 iki_kaplumbaga.launch.py"]
    subgraph KT1 ["/kt1"]
        D1(["🧠 /kt1/daire_param"]) -- "/kt1/turtle1/cmd_vel<br/>geometry_msgs/msg/Twist" --> S1(["🐢 /kt1/sim"])
    end
    subgraph KT2 ["/kt2"]
        D2(["🧠 /kt2/daire_param"]) -- "/kt2/turtle1/cmd_vel<br/>geometry_msgs/msg/Twist" --> S2(["🐢 /kt2/sim"])
    end
    L -.-> D1
    L -.-> S1
    L -.-> D2
    L -.-> S2
```

Launch dosyası dört düğümü başlatır. `daire_param` kodunda konu adı başında `/` olmadan, **göreli** olarak yazılmıştır (`turtle1/cmd_vel`). ROS 2 göreli adların önüne düğümün namespace'ini ekler:

| Namespace | Simülatör | Hareket düğümü | Konu |
|---|---|---|---|
| `kt1` | `/kt1/sim` | `/kt1/daire_param` | `/kt1/turtle1/cmd_vel` |
| `kt2` | `/kt2/sim` | `/kt2/daire_param` | `/kt2/turtle1/cmd_vel` |

Böylece aynı kod iki kez çalıştığı halde her `daire_param` yalnızca kendi kaplumbağasını sürer; iki kaplumbağanın konuları birbirine karışmaz.

### Parametreler Nereden Gelir?

```mermaid
flowchart LR
    H1["⌨️ hiz1"] -- "dogrusal_hiz" --> D1(["🧠 /kt1/daire_param"])
    H2["⌨️ hiz2"] -- "dogrusal_hiz" --> D2(["🧠 /kt2/daire_param"])
    Y["📄 kaplumbaga_params.yaml"] -- "acisal_hiz<br/>yayin_frekansi" --> D1
    Y -- "acisal_hiz<br/>yayin_frekansi" --> D2
```

`daire_param` düğümünün üç parametresi vardır:

| Parametre | Koddaki varsayılan | `kt1` | `kt2` | Kaynağı |
|---|---|---|---|---|
| `dogrusal_hiz` | 2.0 | 2.0 | 1.0 | `hiz1` / `hiz2` argümanı |
| `acisal_hiz` | 1.0 | 1.0 | -2.0 | YAML dosyası |
| `yayin_frekansi` | 10.0 | 10.0 Hz | 20.0 Hz | YAML dosyası |

### Daire Geometrisi

`daire_param` her zamanlayıcı adımında aynı `Twist` mesajını yayınlar: `linear.x = dogrusal_hiz`, `angular.z = acisal_hiz`. Sabit doğrusal ve açısal hızla ilerleyen kaplumbağa bir daire çizer:

- **Yarıçap:** `r = dogrusal_hiz / |acisal_hiz|`
- **Bir tur süresi:** `T = 2π / |acisal_hiz|`
- **Yön:** `acisal_hiz` pozitifse saat yönünün tersine, negatifse saat yönünde

| Çalıştırma | Kaplumbağa | `dogrusal_hiz` | `acisal_hiz` | Yarıçap | Tur süresi | Yön |
|---|---|---|---|---|---|---|
| Varsayılan | `kt1` | 2.0 | 1.0 | 2.0 | ≈ 6.3 s | saat yönü tersi |
| Varsayılan | `kt2` | 1.0 | -2.0 | 0.5 | ≈ 3.1 s | saat yönü |
| Parametreli | `kt1` | 1.0 | 1.0 | 1.0 | ≈ 6.3 s | saat yönü tersi |
| Parametreli | `kt2` | 3.0 | -2.0 | 1.5 | ≈ 3.1 s | saat yönü |

Tur süresi yalnızca açısal hıza bağlı olduğu için `hiz1` / `hiz2` değiştirildiğinde daireler büyüyüp küçülür ama bir turu tamamlama süreleri aynı kalır.

> ⚠️ TurtleSim penceresi yaklaşık 11 × 11 birimdir ve kaplumbağa ortadan başlar. Yarıçap 4'ü geçerse (örneğin `hiz1:=5.0`) kaplumbağa duvara çarpar ve terminalde `Oh no! I hit the wall!` uyarısı görünür.

## Bonus: Parametreler YAML Dosyasından

Açısal hız ve yayın frekansı koda veya launch dosyasına gömülü değildir; `config/kaplumbaga_params.yaml` dosyasından okunur:

```yaml
/kt1/daire_param:
  ros__parameters:
    acisal_hiz: 1.0        # saat yönünün tersine, büyük daire
    yayin_frekansi: 10.0

/kt2/daire_param:
  ros__parameters:
    acisal_hiz: -2.0       # saat yönünde, daha küçük daire
    yayin_frekansi: 20.0
```

Dosyadaki anahtarlar `/<namespace>/<düğüm_adı>` biçimindedir; böylece tek bir YAML dosyası iki düğüme farklı değerler verir. Launch dosyası her `daire_param` düğümüne önce bu dosyayı, ardından komut satırından gelen `dogrusal_hiz` değerini iletir:

```python
parameters=[
    params_file,
    {'dogrusal_hiz': ParameterValue(hiz1, value_type=float)},
],
```

`dogrusal_hiz` YAML dosyasında bilerek yer almaz: hız tek bir kaynaktan, `hiz1` / `hiz2` argümanlarından gelir.

Parametrelerin düğümlere ulaştığı, launch çalışırken ikinci bir terminalde kontrol edilebilir:

**bash terminal**
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 node list
ros2 param get /kt1/daire_param dogrusal_hiz
ros2 param get /kt2/daire_param dogrusal_hiz
ros2 param get /kt2/daire_param acisal_hiz
```
---

**zsh terminal**
```zsh
source /opt/ros/humble/setup.zsh
source ~/ros2_ws/install/setup.zsh
ros2 node list
ros2 param get /kt1/daire_param dogrusal_hiz
ros2 param get /kt2/daire_param dogrusal_hiz
ros2 param get /kt2/daire_param acisal_hiz
```

![parametre kontrolü](images/parametreler.png)

*Şekil 8: Varsayılan çalıştırmada parametre kontrolü. `ros2 node list` dört düğümü namespace'leriyle listeler. `dogrusal_hiz` değerleri `hiz1` ve `hiz2` argümanlarının varsayılanlarıdır (2.0 ve 1.0). `/kt2/daire_param` için `acisal_hiz` değerinin `-2.0` olması, bu değerin koddaki varsayılandan (1.0) değil YAML dosyasından geldiğini gösterir.*

Farklı bir YAML dosyası kullanmak için `params_file` argümanı verilir:

**bash terminal**
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py params_file:=/tam/yol/benim_params.yaml
```
---

**zsh terminal**
```zsh
ros2 launch launch_py iki_kaplumbaga.launch.py params_file:=/tam/yol/benim_params.yaml
```

**Düğüm çalışırken parametreyi değiştirmek için:**

**bash terminal**
```bash
ros2 param set /kt1/daire_param acisal_hiz 1.5
```
---

**zsh terminal**
```zsh
ros2 param set /kt1/daire_param acisal_hiz 1.5
```

`daire_param` parametreleri her zamanlayıcı adımında yeniden okuduğu için yeni değer, düğümü yeniden başlatmadan hemen devreye girer ve `kt1`'in dairesi küçülür.

## Konuları Dinleme

Launch çalışırken konuları listelemek için:

**bash terminal**
```bash
ros2 topic list
```
---

**zsh terminal**
```zsh
ros2 topic list
```

Her kaplumbağanın kendi `cmd_vel`, `pose` ve `color_sensor` konuları `/kt1/turtle1/...` ve `/kt2/turtle1/...` altında ayrı ayrı görünür.

`kt1` için yayınlanan hız komutlarını görmek için:

**bash terminal**
```bash
ros2 topic echo /kt1/turtle1/cmd_vel
```
---

**zsh terminal**
```zsh
ros2 topic echo /kt1/turtle1/cmd_vel
```

Varsayılan çalıştırmada her mesajda `linear.x: 2.0` ve `angular.z: 1.0` görünür; `/kt2/turtle1/cmd_vel` konusunda ise `linear.x: 1.0` ve `angular.z: -2.0` yayınlanır.

## rqt_graph

Launch çalışırken yeni bir terminalde:

**bash terminal**
```bash
rqt_graph
```
---
**zsh terminal**
```zsh
rqt_graph
```

![rqt_graph](images/rqt_graph.png)

*Şekil 9: Çalışan düğümlerin grafiği. Düğümler namespace'lerine göre iki kutuda gruplanmıştır: `/kt1` kutusunda `/kt1/daire_param` düğümü `/kt1/turtle1/cmd_vel` konusuna yayın yapar ve `/kt1/sim` bu komutlarla kaplumbağayı hareket ettirir; `/kt2` kutusunda aynı yapı `/kt2` adlarıyla tekrar eder. İki kutu arasında hiçbir ok olmaması, namespace'lerin iki kaplumbağayı birbirinden tamamen ayırdığını gösterir. (`/kt2` kutusunun kırmızı görünmesi, ekran görüntüsü alınırken farenin üzerinde olmasından kaynaklanan vurgudur.)*

## Paket Yapısı

```text
iki_kaplumbaga_launch/
├── README.md                          # Bu dosya: kurulum ve çalıştırma
├── images/                            # Ekran görüntüleri
│   ├── launch_acilis.png
│   ├── launch_terminal.png
│   ├── iki_kaplumbaga.png
│   ├── show_args.png
│   ├── parametreli_terminal.png
│   ├── parametreli_iki_kaplumbaga.png
│   ├── kt1_varsayilan.png
│   ├── kt2_varsayilan.png
│   ├── kt1_parametreli.png
│   ├── kt2_parametreli.png
│   ├── parametreler.png
│   └── rqt_graph.png
├── launch/
│   └── iki_kaplumbaga.launch.py       # İki simülatör + iki hareket düğümü, hiz1/hiz2 argümanları
├── config/
│   └── kaplumbaga_params.yaml         # Bonus: açısal hız ve yayın frekansı
├── launch_py/
│   ├── __init__.py
│   └── daire_param.py                 # Daire çizdiren yayıncı düğüm
├── package.xml                        # Paket bilgisi ve bağımlılıklar
├── setup.py                           # Python kurulumu, entry_points, launch/config kopyalama
├── setup.cfg
├── LICENSE
├── resource/
└── test/
```

---

*Bu depo ödev amaçlı hazırlanmıştır.*
