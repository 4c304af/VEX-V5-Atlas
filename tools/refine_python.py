"""Apply reproducible terminology and authored corrections without touching code."""
from pathlib import Path
import re,json
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
DEVICES={
    'Accelerometer':'加速度计','Addressable LED':'可寻址 LED 灯带','Analog device':'模拟输入设备','analog device':'模拟输入设备',
    'Bumper Switch':'碰撞开关','Digital In device':'数字输入设备','Digital Out device':'数字输出设备',
    'Optical Shaft Encoder':'光轴编码器','3-Wire Expander':'三线端口扩展器','Gyro Sensor':'陀螺仪',
    'LED Indicator':'LED 指示灯','Light Sensor':'光线传感器','Limit Switch':'限位开关','Line Tracker':'巡线传感器',
    'Object Sensor':'物体检测传感器','Potentiometer':'电位器','Potentiometer V2':'第二代电位器','Range Finder':'超声波测距传感器',
    '6-Axis Arm':'六轴机械臂','Brain':'主控器','Controller':'遥控器','Distance Sensor':'距离传感器','GPS Sensor':'GPS 定位传感器',
    'Optical Sensor':'光学传感器','Rotation Sensor':'旋转传感器','Vision Sensor':'视觉传感器','AI Vision Sensor':'AI 视觉传感器',
    'Inertial Sensor':'惯性传感器','Motor':'电机','motor':'电机','Motor Group':'电机组','motor group':'电机组',
    'DC motor':'直流电机','Motor 393':'393 电机','Servo Motor':'舵机','Magnet':'电磁铁','Screen':'屏幕','screen':'屏幕',
    'Button':'按钮','button':'按钮','Axis':'摇杆轴','axis':'摇杆轴',
}
def device_name(text):
    return DEVICES.get(text)

def event_condition(text):
    text=re.sub(r'^the ','',text).rstrip('.')
    for suffix,action in [("'s value changes",'读数发生变化'),(' is pressed','被按下'),(' is released','被松开'),
                          (' detects an object','检测到物体'),(' detects a collision','检测到碰撞'),
                          (' detects a sudden impact or collision','检测到突然撞击或碰撞')]:
        if text.endswith(suffix):
            name=device_name(text[:-len(suffix)])
            if name:return name+action
    return None

def authored_template(original):
    """Translate repeated API boilerplate from explicit, reviewed English patterns."""
    for pattern,fmt in [
        (r'^as the example (.+?)(?:\'s)? name\. Replace it with your own configured name as needed\.$','作为{0}的示例名称，可按需替换为实际配置的名称。'),
        (r'^(?:– |— )?(?:creates|Create|Creates) an? (.+?)\.$','创建一个{0}对象。'),
        (r'^Constructor (?:–|—) Manually initialize and configure an? (.+?)\.$','构造函数 — 手动初始化并配置{0}。'),
        (r'^Constructor (?:–|—) Manually initialize an? (.+?)\.$','构造函数 — 手动初始化{0}。'),
        (r'^The 3-Wire Port that the (.+?) is connected to:$','{0}所连接的三线端口：'),
        (r'^The Smart Port that the (.+?) is connected to, written as$','{0}所连接的智能端口，写作'),
        (r'^The Smart Port that the (.+?) is connected to, from 1 to 21\.$','{0}所连接的智能端口，范围为 1 至 21。'),
        (r'^objects, which are necessary for configuring an? (.+?) outside of VEXcode\.$','对象，以便在 VEXcode 设备配置之外手动配置{0}。'),
        (r'^objects, which are necessary for configuring an? (.+?)\.$','对象，以便配置{0}。'),
    ]:
        match=re.match(pattern,original)
        if match:
            name=device_name(match.group(1))
            if name:return fmt.format(name)
    match=re.match(r'^(?:– |— )?(?:Registers|registers) a function to (?:be called whenever|run when|run whenever) (.+?)\.$',original)
    if match:
        condition=event_condition(match.group(1))
        if condition:return '注册一个回调函数，每当'+condition+'时执行。'
    match=re.match(r'^that executes when (.+?)\.$',original)
    if match:
        condition=event_condition(match.group(1))
        if condition:return '，在'+condition+'时执行。'
    return None

def polish(original,value):
    authored=authored_template(original)
    if authored is not None:return authored
    # Parameter names remain identifiers even when upstream omits Markdown code fences.
    if re.fullmatch(r'[a-z][a-z0-9]*_[a-z0-9_]+|[A-Za-z_]+[0-9]+',original):return original
    replacements={'违约':'默认','缺省':'默认','终端效果器':'末端执行器','末端效果器':'末端执行器',
      '终端执行器':'末端执行器','旋杆':'摇杆','发动机':'电机','马达':'电机','惯性感应器':'惯性传感器',
      '感应器':'传感器','回调功能':'回调函数','回调函式':'回调函数','浮标':'浮点数','浮子':'浮点数',
      '电机群':'电机组','运动组':'电机组','运动或电机组':'电机或电机组','螺旋':'旋转',
      '扭扭':'扭矩','线索':'线程','自治':'自动','自主时期':'自动阶段','驾驶员控制':'手动控制',
      '布林':'布尔','字串':'字符串','元件':'组件','脉搏':'脉冲',
      '图普尔':'元组','图普':'元组','价值':'值','构建器':'构造函数','构造器':'构造函数',
      '变异器':'设置方法','变异方法':'设置方法','班级':'类','天体':'物体',
      '学位':'度','每分钟轮值':'每分钟转数','每分钟轮调':'每分钟转数',
      '颜色签名':'颜色特征','颜色符号':'颜色特征','颜色代码':'颜色码','脑部':'主控器'}
    for a,b in replacements.items():value=value.replace(a,b)
    if 'heading' in original.lower():
        for a in ['标题','当前方向','航向']:value=value.replace(a,'航向角')
        value=value.replace('航向角角','航向角')
    if 'thread' in original.lower():value=value.replace('线条','线程')
    if 'motor' in original.lower():
        value=value.replace('机动车','电机').replace('汽车','电机').replace('智能车','智能电机')
    if 'drivetrain' in original.lower():value=value.replace('驱动器','传动系统').replace('火车','传动系统')
    if 'Controller' in original and 'Motor Controller' not in original:value=value.replace('控制器','遥控器')
    if 'driver control' in original.lower():
        value=value.replace('驱动器控制','手动控制').replace('驱动程序控制','手动控制').replace('驱动程序控件','手动控制')
    if 'high' in original.lower() and 'low' in original.lower():
        value=value.replace('高温','高电平').replace('低温','低电平')
    value=value.replace('惰性传感器','惯性传感器').replace('功率计','电位器').replace('电磁计','电位器').replace('布伦语Name','布尔值').replace('每分钟革命','每分钟转数').replace('充气器','气动装置')
    if 'torque' in original.lower():value=value.replace('扭矩装置','扭矩单位')
    return value
def main():
    # Reconstruct every source fragment so editorial changes also work in a fresh
    # checkout with a complete translation cache and no ignored build artifacts.
    import build_docs as compiler
    snapshot=json.loads((ROOT/'sources/python-manifest.json').read_text(encoding='utf-8'))
    compiler.DOC_IDS.update(entry['id'] for entry in snapshot['documents'])
    pending={}
    for entry in snapshot['documents']:
        soup,_=compiler.compile_doc(entry)
        for el in soup.find_all(True):
            if compiler.needs_translation(el):
                inner=el.decode_contents()
                pending[compiler.hashlib.sha256(inner.encode()).hexdigest()]=inner
    target=ROOT/'sources/python-translation-cache.json';cache=json.loads(target.read_text(encoding='utf-8'))
    editorial=json.loads((ROOT/'sources/python-editorial.json').read_text(encoding='utf-8'))
    for key,inner in pending.items():
        previous=cache.get(key,compiler.CACHE.get(key))
        if previous is None:continue
        en=BeautifulSoup(inner,'html.parser');zh=BeautifulSoup(previous,'html.parser')
        english=[n for n in en.find_all(string=True) if not n.find_parent(['code','pre']) and str(n).strip()]
        chinese=[n for n in zh.find_all(string=True) if not n.find_parent(['code','pre']) and str(n).strip()]
        aligned=english
        if len(english)!=len(chinese):
            aligned=[n for n in english if editorial.get(str(n).strip(),None)!='']
        if len(aligned)!=len(chinese) and key not in cache:
            # Older shared translations can reorder prose around protected tags.
            # Keep those full-fragment translations unless all prose is authored.
            if not all(str(n).strip() in editorial for n in english):continue
            aligned=[];chinese=[]
        else:
            assert len(aligned)==len(chinese),(key,len(english),len(chinese),inner)
        fallback={id(original):str(value) for original,value in zip(aligned,chinese)}
        for original in english:
            text=str(original).strip()
            value=editorial[text] if text in editorial else polish(text,fallback[id(original)])
            original.replace_with(value)
        cache[key]=str(en)
    target.write_text(json.dumps(cache,ensure_ascii=False,indent=1),encoding='utf-8')
    print('Refined Python cache:',len(cache),'fragments')
if __name__=='__main__':main()
