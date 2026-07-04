JR/T 0315—2024

# 区域性股权市场跨链数据规范

# Specification for regional equity markets cross-chain data

2024-11-20 发布

2024-11-20 实施

## 目 次

前言....II引言....III1 范围....12 规范性引用文件....13 术语和定义....14 跨链数据分类....25 主体对象信息....26 账户对象信息....37 产品对象信息....48 转让报告对象信息....69 登记对象信息....610 资金结算对象信息....711 信披对象信息....812 财务报表信息....913 监管信息....10附录A（规范性）跨链数据模型....11A.1 主体模型设计....11A.2 账户模型设计....23A.3 产品模型设计....26A.4 转让报告模型设计....38A.5 登记模型设计....42A.6 资金结算模型设计....49A.7 信披模型设计....51A.8 财务报表模型设计....61A.9 监管模型设计....86A.10 枚举项信息....90A.11 预定义类型信息....131参考文献....133

## 前 言

该公式表示：本文件按照GB/T 1.1—2020《标准化工作导则 第1部分：标准化文件的结构和起草规则》的规定起草。
本文件按照GB/T 1.1—2020《标准化工作导则 第1部分：标准化文件的结构和起草规则》的规定起草。

请注意本文件的某些内容可能涉及专利。本文件的发布机构不承担识别专利的责任。

本文件由全国金融标准化技术委员会证券分技术委员会（SAC/TC 180/SC4）提出。

本文件由全国金融标准化技术委员会（SAC/TC 180）归口。

本文件起草单位：中国证券监督管理委员会科技监管司、中国证券监督管理委员会市场监管二司、中证信息技术服务有限责任公司、深圳证券通信有限公司、南京大学、同济大学、北京股权交易中心有限公司、江苏股权交易中心有限责任公司、上海股权托管交易中心股份有限公司、浙江省股权交易中心有限公司、深圳前海股权交易中心有限公司、上海边界智能科技有限公司、中诚区块链研究院（南京）有限公司、南京数字金融产业研究院有限公司、梧桐链数字科技研究院（苏州）有限公司、中钞信用卡产业发展有限公司杭州区块链技术研究院。

本文件主要起草人：彭枫、赵滨、谷新萍、王凤冬、李宇、陈柏峰、王继伟、杨博、马堃、曹恒、太贤美、陈莹、马小峰、李思颖、陈小泉、王强、朱培、周耀亮、林智辰、葛浩、陶祖国、邵洪峰、孙北北、胡爽峰、肖东、迟云蔚、万强、叶蔚、张一锋、王加楠。

## 引 言

区域性股权市场是服务所在省级行政区域内中小微企业的私募股权市场，是多层次资本市场体系重要组成部分，是地方扶持中小微企业政策措施的综合运用平台，也是一类地方金融组织。同时要看到，区域性股权市场也存在功能发挥不畅、地方监管制度体系不完善、业务系统多样异构、数据规范性差、业务规则不完备等问题。区块链具有数据透明、不易篡改、可追溯等技术优势，在促进数据共享、优化业务流程、降低运营成本、提升协同效率、建设可信体系等方面具有积极作用。基于监管链和地方业务链的双层架构，可以更好支持区域性股权市场企业赋能服务、业务创新并逐步实现穿透式监管。为建成物理分散、逻辑统一的区域性股权市场新型金融基础设施，有必要定义监管链与各地方业务链的跨链对接数据规范。

本规范在全面调研区域性股权市场业务规范和各地方业务种类、业务流程、业务数据的基础上，充分考虑区域性股权市场的主要业务情况，从主体、账户、产品、转让报告、登记、资金结算、信披、财务报表、监管九个维度对业务数据信息进行了定义和详细描述。基于以上信息，建立了区域性股权市场逻辑统一的跨链数据规范。

# 区域性股权市场跨链数据规范

## 1 范围

本文件规定了区域性股权市场中地方业务链与监管链跨链对接的数据规范，包含跨链数据分类、主体对象信息要求、账户对象信息要求、产品对象信息要求、转让报告对象信息要求、登记对象信息要求、资金结算对象信息要求、信披对象信息要求、财务报表对象信息要求、监管对象信息要求。

本文件适用于证券期货业机构在区域性股权市场中进行地方业务链及与地方业务链对接的地方业务系统建设或服务运营。

注：本文件不适用于涉及国家秘密的数据。

## 2 规范性引用文件

下列文件中的内容通过文中的规范性引用而构成本文件必不可少的条款。其中，注日期的引用文件，仅该日期对应的版本适用于本文件；不注日期的引用文件，其最新版本（包括所有的修改单）适用于本文件。

GB/T 2260 中华人民共和国行政区划代码

GB/T 11457 信息技术 软件工程术语

GB/T 12406 表示货币的代码

GB/T 25069 信息安全技术 术语

## 3 术语和定义

GB/T 11457、GB/T 18391.1、GB/T 20000.1、GB/T 25069界定的以及下列术语和定义适用于本文件。

3.1

跨链 cross chain

实现在区块链之间的双向信息交互、信息验证与服务调用的技术。

3.2

属性 attribute

一个对象或实体的特征。

3.3

类 class

具有相同属性、操作、方法、关系和语义的对象集合的描述。

## 3.4

## 数据 data

信息的可再解释的形式化表示，以适用于通信、解释或处理。

注：数据可以由人工或自动的方式加工、处理。

## 3.5

## 数据类型 datatype

一些可区分的值的集合，这种区别由这些值的性质以及对这些值的运算所表征。

## 3.6

值 value

数据的值。

## 3.7

值域 value domain; VD

允许值的集合。

## 4 跨链数据分类

本文件涉及的跨链数据类型按主题划分为9个维度，主要包括实际业务中所涉及的主体（投资方、融资方、中介机构等）、账户（包含证券账户与资金账户）、非公开发行融资与挂牌产品、转让报告、登记、资金结算、信披等。

数据形成主体、账户、产品、转让报告、登记、资金结算、信披、财务报表、监管等数据分类。根据数据结构分类方案，按照对象类分为若干级别分类，基于该对象的实际业务填写必要或非必要的所有源数据的值。

## 5 主体对象信息

主体对象用于记录区域性股权市场各类参与方，既包括融资企业、投资方、中介机构，也包括交易市场、登记托管机构等。主体对象信息划分为1级到5级属性分类，属性分类应符合表1的内容。其中包括机构或个人主体的基本信息及通用信息、资质信息等；基于该主体的实际业务填写必要或非必要的所有源数据的值，如：姓名、统一社会信用代码、行政区域、资质类别、角色类型等。

表 1 主体对象信息分类表

1级分类 | 2级分类 | 3级分类 | 4级分类 | 5级分类主体信息 | 主体基本信息 | 主体通用信息 | — | —主体信息 | 主体基本信息 | 主体资质信息 | 资质信息 | —资质认证信息 | —投资者适当性信息 | 投资者适当性信息适当性分类信息适当性基本信息适当性文件信息机构主体信息 | 机构基本信息 | 基本信息描述 | —人员构成统计信息 | —子公司/分支机构信息 | —主要人员信息 | —个人主体信息 | 个人主体基本信息 | — | —

表 1中第 3 级至 5级分类的具体信息要求如下：

——3 级分类：

 主体通用信息应符合 A.1.1.1；

 个人主体基本信息应符合 A.1.3。

——4 级分类-主体资质信息：

 资质信息应符合 A.1.1.2.1；

 资质认证信息应符合 A.1.1.2.2。

——4 级分类-机构基本信息：

 基本信息描述应符合 A.1.2.1；

 人员构成统计信息应符合 A.1.2.2；

 子公司/分支机构信息应符合 A.1.2.3；

 主要人员信息应符合 A.1.2.4。

——5 级分类-投资者适当性信息：

 投资者适当性信息应符合 A.1.1.2.3，a）投资者适当性信息；

 适当性分类信息应符合 A.1.1.2.3，b）适当性分类信息；

 适当性基本信息应符合 A.1.1.2.3，c）适当性基本信息；

 适当性文件信息应符合 A.1.1.2.3，d）适当性文件信息。

## 6 账户对象信息

账户对象用于记录市场主体开展证券和资金转让、托管等业务时在区域性股权市场开立的账户信息，包括证券账户、资金账户、游客账户三类。账户对象信息划分为1级到3级属性分类，应符合表2的要求。例如：2级子类包括账户基本信息、账户生命周期信息、账户关联信息。

用户根据实际业务的类别和信息层级，主要分为账户基本信息（含账户所属主体、账户类型、状态等）、账户生命周期（开户、销户、冻结、解冻）及账户关联信息（如：资金账户与证券账户关联关系、关联的账户主体与开户文件等）。

表 2 账户对象信息分类

1级分类 | 2级分类 | 3级分类账户信息 | 账户基本信息 | —账户生命周期信息 | 开户信息销户信息冻结信息解冻信息账户关联信息 | —

表2中第2级至3级分类的具体信息要求如下：

——2 级分类：

 账户基本信息应符合 A.2.1；

 账户关联信息应符合 A.2.3。

——3 级分类-账户生命周期信息：

 开户信息应符合 A.2.2.1；

 销户信息应符合 A.2.2.2；

 冻结信息应符合 A.2.2.3；

 解冻信息应符合 A.2.2.4。

## 7 产品对象信息

产品对象用于记录在区域性股权市场非公开发行转让、登记托管的各类证券和其他金融产品。产品对象信息划分为1级到4级属性分类，应符合表3的要求。例如：2级子类包括基本信息、产品标的信息、非公开发行信息、转让信息、托管信息、服务状态信息。产品对象对各类产品进行全生命周期管理，包括挂牌类产品、非公开发行类产品（股权、股份、可转债/合规发行的其他债券品种等）、托管类产品。

表 3 产品对象信息分类

1级分类 | 2级分类 | 3级分类 | 4级分类产品信息 | 基本信息 | 产品基本信息 | —服务方信息 | 服务方基本信息服务方收费增信信息产品文件信息 | —产品标的信息 | 资金用途信息 | —经营用途信息 | —投资组合信息 | —非公开发行信息 | 非公开发行基本信息 | —备案信息 | —私募股权非公开发行信息 | —可转债/合规发行的其他债券品种发行信息 | 可转债/合规发行的其他债券品种发行基本信息产品信息 | 非公开发行信息 | 可转债/合规发行的其他债券品种发行信息 | 逾期信息转让信息 | 转让状态信息 | —挂牌信息 | —摘牌信息 | —托管信息 | — | —服务状态信息 | 服务基本信息 | —停止服务信息 | 转板信息收购信息

表3中第2级至4级分类的具体信息要求如下：

——2 级分类：

 托管信息应符合 A.3.5。

——3 级分类-基本信息：

 产品基本信息应符合 A.3.1.1；

 产品文件信息应符合 A.3.1.3。

——3 级分类-产品标的信息：

 资金用途信息应符合 A.3.2.1；

 经营用途信息应符合 A.3.2.2；

 投资组合信息应符合 A.3.2.3。

——3 级分类-非公开发行信息：

 非公开发行基本信息应符合 A.3.3.1；

 备案信息应符合 A.3.3.2；

 私募股权非公开发行信息应符合 A.3.3.3。

——3 级分类-转让信息：

 转让状态信息应符合 A.3.4.1；

 挂牌信息应符合 A.3.4.2；

 摘牌信息应符合 A.3.4.3。

——3 级分类-服务状态信息：

 服务基本信息应符合 A.3.6.1。

——4 级分类-服务方信息：

 服务方基本信息应符合 A.3.1.2.1；

 服务方收费应符合 A.3.1.2.2；

 增信信息应符合 A.3.1.2.3。

——4 级分类-可转债/合规发行的其他债券品种发行信息：

 可转债/合规发行的其他债券品种发行基本信息应符合 A.3.3.4.1；

 逾期信息应符合 A.3.3.4.2。

——4 级分类-停止服务信息：

 转板信息应符合 A.3.6.2.1；

 收购信息应符合 A.3.6.2.2。

## 8 转让报告对象信息

转让报告对象用于记录在区域性股权市场开展的证券交易以及相关的场外金融交易。转让报告对象信息划分为1级到4级属性分类，应符合表4的要求，例如：2级子类包括转让基本信息、转让成交信息、交易中介信息。

表 4 转让报告对象信息

1级分类 | 2级分类 | 3级分类 | 4级分类转让报告信息 | 转让基本信息 | 基本信息描述 | —转让资产信息 | 交易资产托管状态已托管交易资产转让未托管交易资产转让转让成交信息 | 成交内容信息 | —融资类转让成交方信息 | —其他交易类型的转让成交方信息 | —成交核验信息 | —交易中介信息 | — | —

表4中第2级至4级分类的具体信息要求如下：

—2 级分类：

 交易中介信息应符合 A.4.3。

——3 级分类-转让基本信息：

 基本信息描述应符合 A.4.1.1。

——3 级分类-转让成交信息：

 成交内容信息应符合 A.4.2.1；

 融资类转让成交方信息应符合 A.4.2.2；

 其他交易类型的转让成交方信息应符合 A.4.2.3；

 成交核验信息应符合 A.4.2.4。

——4 级分类-转让资产信息：

 交易资产托管状态应符合 A.4.1.2.1；

 已托管交易资产转让应符合 A.4.1.2.2；

 未托管交易资产转让应符合 A.4.1.2.3。

## 9 登记对象信息

登记对象用于记录区域性股权市场参与主体的证券及其他权益的登记情况。登记对象信息划分为1级到4级属性分类，应符合表5的要求。

表 5 登记对象信息

1级分类 | 2级分类 | 3级分类 | 4级分类登记信息 | 登记基本信息 | — | —登记信息 | 权利登记 | 权利基本信息 | 权利登记基本信息描述确权记录代持信息描述可用登记质押登记冻结登记状态信息描述名册登记 | 名册基本信息 | —股东名册 | —金融债权人名册 | —基金投资人名册 | —

表5中第2级至4级分类的具体信息要求如下：

——2 级分类：

 登记基本信息应符合 A.5.1。

——3 级分类-名册登记：

 名册基本信息应符合 A.5.3.1；

 股东名册应符合 A.5.3.2；

 金融债权人名册应符合 A.5.3.3；

 基金投资人名册应符合 A.5.3.4。

——4 级分类-权利基本信息：

 权利登记基本信息描述应符合 A.5.2.1.1；

 确权记录应符合 A.5.2.1.2；

 代持信息描述应符合 A.5.2.1.3；

 可用登记应符合 A.5.2.1.4；

 质押登记应符合 A.5.2.1.5；

 冻结登记应符合 A.5.2.1.6；

 状态信息描述应符合 A.5.2.1.7。

## 10 资金结算对象信息

资金结算对象记录与转让、资金托管、派息等相关的资金结算内容，资金结算对象信息划分为1级到2级属性分类，应符合表6的要求。

表 6 资金结算对象信息

1级分类 | 2级分类资金结算信息 | 资金结算基本信息转出方信息转入方信息

表6中第2级分类的具体信息要求如下：

——资金结算基本信息应符合 A.6.1；

——转出方信息应符合 A.6.2；

——转入方信息应符合 A.6.3。

## 11 信披对象信息

基于区域性股权市场的广义信披概念，信披对象记录市场主体12大类信息，包括信披基本信息、企业信息、企业报告信息、公告信息、重大事件信息、诚信档案、财务信息、企业经营信息、第三方拓展信息、历史沿革、中介业务开展情况、风险处置情况等，信披对象信息划分为1级到3级属性分类，应符合表7的要求。

表 7 信披对象信息

1级分类 | 2级分类 | 3级分类信披信息 | 信披基本信息 | —企业信息 | —企业报告信息 | —公告信息 | —重大事件信息 | —诚信档案 | 事项基本信息事项明细信息财务信息 | 基本财务信息财务报表文件企业经营信息 | 经营基本信息投融资信息
第三方拓展信息 | —历史沿革 | 历史沿革基本信息上市挂牌信息中介业务开展情况 | —风险处置情况 | —

表7中第2级至3级分类的具体信息要求如下：

——2 级分类：

 信披基本信息应符合 A.7.1；

 企业信息应符合 A.7.2；

 企业报告信息应符合 A.7.3；

 公告信息应符合 A.7.4；

 重大事件信息应符合 A.7.5；

 第三方拓展信息应符合 A.7.9；

 中介业务开展情况应符合 A.7.11；

 风险处置情况应符合 A.7.12。

——3 级分类-诚信档案：

 事项基本信息应符合 A.7.6.1；

 事项明细信息应符合 A.7.6.2。

——3 级分类-财务信息：

 基本财务信息应符合 A.7.7.1；

 财务报表文件应符合 A.7.7.2。

——3 级分类-企业经营信息：

 经营基本信息应符合 A.7.8.1；

 投融资信息应符合 A.7.8.2。

——3 级分类-历史沿革：

 历史沿革基本信息应符合 A.7.10.1；

 上市挂牌信息应符合 A.7.10.2。

## 12 财务报表信息

财务报表用于记录区域性股权市场及其服务企业一定时期资金、利润状况的会计报表。财务报表对象信息划分为1级到4级属性分类，应符合表8的要求。

表 8 财务报表对象信息

1级分类 | 2级分类 | 3级分类 | 4级分类财务报表信息 | 财务报表基本信息 | — | —运营机构财务简况 | 运营机构利润简况 | —运营机构资产负债简况 | —运营机构现金流简况 | —企业合并财务报表 | 企业报表调整说明 | —企业合并资产负债表 | 流动资产非流动资产流动负债非流动负债所有者权益(或股东权益)企业合并利润表 | —企业合并现金流量表 | 经营活动产生的现金流量投资活动产生的现金流量筹资活动产生的现金流量补充材料

表8中第2级至4级分类的具体信息要求如下：

——2 级分类：

 财务报表基本信息应符合 A.8.1。

——3 级分类-运营机构财务简况：

 运营机构利润简况应符合 A.8.2.1；

 运营机构资产负债简况应符合 A.8.2.2；

 运营机构现金流简况应符合 A.8.2.3。

——3 级分类-企业合并财务报表：

 企业报表调整说明应符合 A.8.3.1；

 企业合并利润表应符合 A.8.3.3。

——4 级分类-企业合并资产负债表：

 流动资产应符合 A.8.3.2.1；

 非流动资产应符合 A.8.3.2.2；

 流动负债应符合 A.8.3.2.3；

 非流动负债应符合 A.8.3.2.4；

 所有者权益（或股东权益） 应符合 A.8.3.2.5。

——4 级分类-企业合并现金流量表：

 经营活动产生的现金流量应符合 A.8.3.4.1；

 投资活动产生的现金流量应符合 A.8.3.4.2；

 筹资活动产生的现金流量应符合 A.8.3.4.3；

 补充材料应符合 A.8.3.4.4。

## 13 监管信息

监管对象用于记录在对于区域性股权市场监管对象执行的具体政策记录、监管措施记录及自律监管措施记录等。监管对象信息划分为1级到2级属性分类，应符合表9的要求。

表 9 监管对象信息

1级分类 | 2级分类监管信息 | 基本信息业务规则及执行信息地方法规政策文件及落实信息重大事项报告及措施信息监管措施执行信息

表 9中第 2 级分类的具体信息要求如下：

——基本信息应符合 A.9.1；

——业务规则及执行信息应符合 A.9.2；

——地方法规政策文件及落实信息应符合 A.9.3；

——重大事项报告及措施信息应符合 A.9.4；

——监管措施执行信息应符合 A.9.5。

# 附 录 A

# （规范性）

# 跨链数据模型

## A.1 主体模型设计

## A.1.1 主体基本信息

## A.1.1.1 主体通用信息

主体通用信息包括主体标识、主体对象类型、主体行政区域、主体信息维护时间、备注、投资者统一编码等字段数据类型，应满足表A.1的要求。此处，主体标识为数据标识符。主体对象类型和主体行政区域为枚举值域。

表 A.1 主体通用信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明主体标识 | subject_id | 全局对象主体标识 | CHARACTER | 128 | 地方链不填 | —主体对象类型 | subject_type | — | NUMBER | — | 必填 | 枚举_主体类型主体行政区域 | subject_main_administrative_region | — | NUMBER | — | 必填 | 枚举_境内外类别主体信息维护时间 | subject_create_time | — | TIME | 20 | 必填 | —备注 | subject_remark | — | CHARACTER | 256 | — | —投资者统一编码 | subject_investor_code | — | CHARACTER | 16 | — | —

## A.1.1.2 主体资质信息

## A.1.1.2.1 资质信息

资质信息包括资质类别、市场角色类型、中介资质类型、金融资质类型等字段数据类型，应满足表A.2的要求。

表 A.2 资质信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明资质类别 | subject_qualification_category | — | NUMBER | — | 不必填 | 枚举_主体资质类别市场角色类型 | subject_market_roles_type | — | NUMBER | — | 不必填 | 枚举_市场角色类型中介资质类型 | subject_intermediary_qualification | 以数组形式添加:[1,2,3] | 整型数组 | — | 不必填 | 枚举_中介类型金融资质类型 | subject_financial_qualification_type | 资质类别为2时选择 | NUMBER | — | 不必填 | 枚举_金融资质类型

## A.1.1.2.2 资质认证信息

资质认证信息包括资质代码、资质认证文件、资质认证方、资质认证时间、资质审核方、资质认证描述、审核时间、资质状态等字段数据类型，应满足表A.3的要求。

表 A.3 资质认证信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明资质代码 | subject_qualification_code | — | CHARACTER | 128 | 不必填 | —资质认证文件 | subject_role_qualification_certification_doc | — | 文件对象数组 | — | 不必填 | —资质认证方 | subject_qualification_autenticator | — | CHARACTER | 256 | 不必填 | —资质认证时间 | subject_certification_time | — | TIME | 20 | 不必填 | —资质审核方 | subject_qualification_reviewer | — | CHARACTER | 256 | 不必填 | —资质认证描述 | Subject_certification_description | — | CHARACTER | 256 | 不必填 | —审核时间 | subject_review_time | — | TIME | 20 | 不必填 | —资质状态 | subject_qualification_status | — | BOOLEAN | — | 不必填 | —

## A.1.1.2.3 投资者适当性信息

投资者适当性信息包括投资者适当性信息、适当性分类信息、适当性基本信息、适当性文件信息：a) 投资者适当性信息包括适当性类别、适当性认证子类、适当性认证描述、适当性证明文件、适当性认证方主体引用、适当性认证方主体名称、适当性认证时间、适当性认证状态等字段数据类型，应满足表 A.4的要求。

表 A.4 投资者适当性信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明适当性类别 | subject_investor_qualification | 市场角色类型为投资方 | NUMBER | — | 不必填 | 枚举_适当性类别适当性认证子类 | subject_investor_qualification_sub | — | CHARACTER | 512 | 不必填 | —适当性认证描述 | subject_investor_qualification_description | — | CHARACTER | 512 | 不必填 | —适当性证明文件 | subject_investor_qualification_certi ficate | 投资方填写用于证明适当性的文件 | 文件对象数组 | — | 不必填 | —适当性认证方主体引用 | subject_investor_qualification_certi fier_ref | — | CHARACTER | 256 | 不必填 | —适当性认证方主体名称 | subject_investor_qualification_certi fier_name | — | CHARACTER | 256 | 不必填 | —适当性认证时间 | subject_investor_qualification_certi ficate_time | — | TIME | 20 | 不必填 | —适当性认证状态 | subject_investor_qualification_status | — | BOOLEAN | — | 不必填 | —

b) 适当性分类信息包括投资者类别、普通投资者风险承受能力类别、其他适当性类别等字段数据类型，应满足表 A.5的要求。

表 A.5 适当性分类信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明投资者类别 | Subject_investor_type | — | NUMBER | — | 不必填 | 枚举_投资者类别普通投资者风险承受能力类别 | Subject_investor_risk_asscement_type | — | NUMBER | — | 不必填 | 枚举_普通投资者风险承受能力类别其他适当性类别 | Subject_other_suitability_type | — | CHARACTER | 512 | 不必填 | —

c) 适当性基本信息包括收入来源、可支配年收入情况、资产情况、债务情况、投资知识情况、投资经验、投资期限、金融行业及相关工作经历年限、投资品种、期望收益、风险偏好、可承受的损失等字段数据类型，应满足表 A.6的要求。

表 A.6 适当性基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明收入来源 | Subject_source_of_income | — | NUMBER | — | 不必填 | 枚举_收入来源可支配年收入情况 | subject_disposable_annual_income | — | NUMBER | — | 不必填 | 枚举_可支配年收入情况资产情况 | subject_asset_status | — | NUMBER | — | 不必填 | 枚举_资产情况债务情况 | subject_debt_status | — | NUMBER | — | 不必填 | 枚举_债务情况投资知识情况 | subject_investment_knowledge_status | — | NUMBER | — | 不必填 | 枚举_投资知识情况投资经验 | subject_investment_experience | — | NUMBER | — | 不必填 | 枚举_投资经验投资期限 | subject_investment_term | — | NUMBER | — | 不必填 | 枚举_投资期限金融行业及相关工作经历年限 | subject_financial_industry_related_working_years | — | NUMBER | — | 不必填 | 枚举_金融行业及相关工作经历年限投资品种 | subject_type_of_investment | — | NUMBER | — | 不必填 | 枚举_投资品种期望收益 | subject_income_expectation | — | NUMBER | — | 不必填 | 枚举_期望收益风险偏好 | subject_risk_of_preference | — | NUMBER | — | 不必填 | 枚举_风险偏好可承受的损失 | subject_affordable_of_loss | — | NUMBER | — | 不必填 | 枚举_可承受的损失

d) 适当性文件信息包括投资者基本信息表、投资者风险承受能力评估问卷、其他适当性证明文件等字段数据类型，应满足表 A.7的要求。

表 A.7 适当性文件信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明投资者基本信息表 | subject_investor_basic_information_form | — | FILE_OBJECT | — | 不必填 | —投资者风险承受能力评估问卷 | subject_risk_assessment_questionnaire_for_investor | — | FILE_OBJECT | — | 不必填 | —其他适当性证明文件 | subject_other_investor_documentary_evidence | — | 文件对象数组 | — | 不必填 | —

## A.1.2 机构基本信息

## A.1.2.1 基本信息描述

基本信息描述包括公司全称、英文名称、公司简称、英文简称、机构性质、所有制性质、法定类型、经济类型、股份制企业类型、规模类型、企业标签、证件类型及证件号码、企业统一编码、注册日期、营业执照、经营范围、企业所属行业、企业所属行业-管理型分类、企业所属行业-大类、企业所属行业-中类、主营业务、公司简介、注册资本、注册资本币种、实收资本、实收资本币种、注册地址、注册地所在省份、注册地所在市、注册地所在区、办公地址、联系地址、联系电话、企业传真、邮政编码、互联网地址、电子邮箱、公司章程、主管单位、股东总数（个）、纳税人识别号、发票开户行、发票账号、发票地址、发票电话、核准时间、参保人数、企业状态、注销原因、注销日期、吊销原因、吊销日期、企业曾用名、人员规模等字段数据类型，应满足表A.8的要求，其中行政区划应满足GB/T2260的要求，货币应满足GB/T 12406的要求。

表 A.8 基本信息描述

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明公司全称 | subject_company_name | — | CHARACTER | 256 | 必填 | —英文名称 | subject_company_english_name | — | CHARACTER | 256 | 不必填 | —公司简称 | subject_company_short_name | — | CHARACTER | 256 | 不必填 | —英文简称 | subject_company_short_english_name | — | CHARACTER | 256 | 不必填 | —机构性质 | subject_organization_nature | — | NUMBER | — | 不必填 | 枚举_机构性质所有制性质 | subject_ownership_nature | — | NUMBER | — | 不必填 | 枚举_所有制性质法定类型 | subject_legal_type | — | NUMBER | — | 不必填 | 枚举_法定类型经济类型 | subject_economic_type | — | NUMBER | — | 不必填 | 枚举_经济类型股份制企业类型 | subject_company_type | 经济类型为股份制企业时必填 | NUMBER | — | 不必填 | 枚举_股份制企业类型规模类型 | subject_scale_type | — | NUMBER | — | 不必填 | 枚举_规模类型企业标签 | enterprise_Label | — | NUMBER | — | 不必填 | 枚举_企业标签证件类型及证件号码 | subject_document_information | 只可选1或者同时提供2/3/4,枚举值用于标记type类型;数据格式为:[{"type":1,"code":"12312312"},{"type":2,"code":"12312312"}] | OBJET_SET | — | 不必填 | 枚举_机构代码类型企业统一编码 | subject_company_code | 辖区编码+企业主体编码+企业分层(类)编码 | CHARACTER | 32 | — | —注册日期 | subject_registry_date | — | DATE | 10 | 不必填 | —营业执照 | subject_business_license | — | 文件对象数组 | — | 不必填 | —经营范围 | subject_business_scope | 填写企业营业执照主营业务 | CHARACTER | 2048 | 不必填 | —企业所属行业 | subject_industry | — | NUMBER | — | 不必填 | 枚举_企业所属行业分类企业所属行业-管理型分类 | subject_industry_classification_management | — | CHARACTER | 16 | 不必填 | 枚举_企业所属行业管理型分类企业所属行业-大类 | subject_industry_classification_division | — | NUMBER | — | 不必填 | 枚举_企业所属行业大类企业所属行业-中类 | subject_industry_classification_group | — | NUMBER | — | 不必填 | 枚举_企业所属行业中类主营业务 | subject_company_business | — | CHARACTER | 2048 | 不必填 | —公司简介 | subject_company_profile | — | TEXT | — | 不必填 | —注册资本 | subject_regi stered_capit al | — | DECIMAL | — | 不必填 | —注册资本币种 | subject_regi stered_capit al_currency | 符合GB/T 12406规定 | CHARACTER | 16 | 不必填 | 枚举_币种类型实收资本 | subject_paid_in_capital | — | DECIMAL | — | 不必填 | —实收资本币种 | subject_paid_in_capital_currency | 符合GB/T 12406规定 | CHARACTER | 16 | 不必填 | 枚举_币种类型注册地址 | subject_regi stered_address | — | CHARACTER | 512 | 不必填 | —注册地所在省份 | subject_province | 符合GB/T 2260规定 | CHARACTER | 32 | 不必填 | —注册地所在市 | subject_city | 符合GB/T 2260规定 | CHARACTER | 32 | 不必填 | —注册地所在区 | subject_dist rict | 符合GB/T 2260规定 | CHARACTER | 32 | 不必填 | —办公地址 | subject_offi ce_address | — | CHARACTER | 512 | 不必填 | —联系地址 | subject_cont act_address | — | CHARACTER | 128 | 不必填 | —联系电话 | subject_cont act_number | — | CHARACTER | 512 | 不必填 | —企业传真 | subject_ente rprise_fax | — | CHARACTER | 64 | 不必填 | —邮政编码 | subject_post al_code | — | CHARACTER | 32 | 不必填 | —互联网地址 | subject_inte rnet_address | 企业官网地址 | CHARACTER | 256 | 不必填 | —电子邮箱 | subject_mail_box | — | CHARACTER | 64 | 不必填 | —公司章程 | subject_association_articles | — | 文件对象数组 | — | 不必填 | —主管单位 | subject_regulator | — | CHARACTER | 128 | 不必填 | —股东总数(个) | subject_shareholders_number | — | NUMBER | — | 不必填 | —纳税人识别号 | subject_taxpayer_id_number | — | CHARACTER | 32 | 不必填 | —发票开户行 | subject_invoice_bank | — | CHARACTER | 128 | 不必填 | —发票账号 | subject_invoice_account_number | — | CHARACTER | 512 | 不必填 | —发票地址 | subject_invoice_address | — | CHARACTER | 256 | 不必填 | —发票电话 | subject_invoice_telephone_number | — | CHARACTER | 32 | 不必填 | —核准时间 | subject_approval_time | — | TIME | 20 | 不必填 | —参保人数 | subject_insured_number | — | NUMBER | — | 不必填 | —企业状态 | subject_company_status | — | NUMBER | — | 不必填 | 枚举_企业状态注销原因 | subject_company_status_deregistration | 简述,限定在300字以内 | CHARACTER | 1024 | 不必填 | —注销日期 | subject_company_status_deregistration_date | — | DATE | 10 | 不必填 | —吊销原因 | subject_company_status_windingup | — | CHARACTER | 1024 | 不必填 | —吊销日期 | subject_company_status_windingup_date | — | DATE | 10 | 不必填 | —企业曾用名 | subject_name_used_before | 以数组形式添加: ["曾用名 1", "曾用名 2"] | 字符型数组 | — | 不必填 | —人员规模 | subject_personnel_size | — | CHARACTER | 512 | 不必填 | —

## A.1.2.2 人员构成统计信息

人员构成统计信息包括统计截止日期、员工人数、拥有 CPA人数、通过司考人数、通过证券从业资格考试人数、通过其他执业资格考试人数等字段数据类型，应满足表 A.9的要求。

表 A.9 人员构成统计信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明统计截止日期 | subject_staff fing_stats_enddate | — | DATE | — | 不必填 | —员工人数 | subject_staff fing_staff_number | — | NUMBER | — | 不必填 | —拥有CPA人数 | subject_staff fing_number_of_CPA | — | NUMBER | — | 不必填 | —通过司考人数 | subject_staff fing_number_of_NJEC | — | NUMBER | — | 不必填 | —通过证券从业资格考试人数 | subject_staff fing_number_of_SAC | — | NUMBER | — | 不必填 | —通过其他执业资格考试人数 | subject_staff fing_number_of_other_certificate | — | NUMBER | — | 不必填 | —

## A.1.2.3 子公司/分支机构信息

子公司/分支机构信息包括子公司/分支机构设立方式、子公司/分支机构主体引用、持股比例等字段数据类型，应满足表 A.10 的要求。

表 A.10 子公司/分支机构信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明子公司/分支机构设立方式 | subject_subsidiary_establishment_mode | — | NUMBER | — | 不必填 | 枚举_公司或机构的设立方式子公司/分支机构主体引用 | subject_staffing_staff_number | — | CHARACTER | 256 | 不必填 | —持股比例 | subjectStaffing_number_of_CPA | — | DECIMAL | 8,4 | 不必填 | —

## A.1.2.4 主要人员信息

主要人员信息包括任职开始日期、任职结束日期、国籍、证件类型、证件号码、证件地址、持股比例、持股数量、联系方式、主要人员备注等字段数据类型，应满足表 A.11的要求。

表 A.11 主要人员信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明任职开始日期 | subject_key_personnel_appointment_start | — | DATE | 10 | 不必填 | —任职结束日期 | subject_key_personnel_appointment_end | — | DATE | 10 | 不必填 | —国籍 | subject_key_personnel_nationality | — | CHARACTER | 128 | 不必填 | —证件类型 | subject_document_type | — | NUMBER | — | 不必填 | 枚举_个人身份证件类型证件号码 | subject_key_personnel_id | — | CHARACTER | 512 | 不必填 | —证件地址 | subject_key_personnel_address | — | CHARACTER | 128 | 不必填 | —持股比例 | subject_key_personnel_shareholding_ratio | — | DECIMAL | — | 不必填 | —持股数量 | subject_key_personnel_shareholding | — | DECIMAL | — | 不必填 | —联系方式 | subject_key_personnel_contact | — | CHARACTER | 512 | 不必填 | —主要人员备注 | subject_key_personnel_re mark | — | CHARACTER | 512 | 不必填 | —

## A.1.3 个人主体基本信息

个人主体基本信息包括个人姓名、个人身份证类型、个人身份证件号、个人证件地址、个人联系地址、个人联系电话、个人手机号、个人传真、邮政编码、电子邮箱、学历、职业、个人所属行业、出生日期、性别、工作单位、投资年限、投资经历、籍贯、省份、城市等字段数据类型，应满足表A.12的要求。

表 A.12 个人主体基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明个人姓名 | subject_investor_name | — | CHARACTER | 512 | 必填 | —个人身份证类型 | subject_id_type | — | NUMBER | — | 必填 | 枚举_个人身份证件类型个人身份证件号 | subject_id_number | — | CHARACTER | 512 | 必填 | —个人证件地址 | subject_id_address | — | CHARACTER | 128 | 不必填 | —个人联系地址 | subject_contact_address | — | CHARACTER | 256 | 不必填 | —个人联系电话 | subject_contact_number | — | CHARACTER | 512 | 不必填 | —个人手机号 | subject_cellphone_number | — | CHARACTER | 512 | 不必填 | —个人传真 | subject_personal_fax | — | CHARACTER | 512 | 不必填 | —邮政编码 | subject_postal_code | — | CHARACTER | 32 | 不必填 | —电子邮箱 | subject_id_doc_mailbox | — | CHARACTER | 32 | 不必填 | —学历 | subject_education | — | NUMBER | — | 不必填 | 枚举_学历职业 | subject_occupation | — | NUMBER | — | 不必填 | 枚举_职业个人所属行业 | subject_industry | — | NUMBER | — | 不必填 | 枚举_企业所属行业管理型分类出生日期 | subject_birthday | — | DATE | 10 | 不必填 | —性别 | subject_gender | — | NUMBER | — | 不必填 | 枚举_性别工作单位 | subject_work_unit | — | CHARACTER | 32 | 不必填 | —投资年限 | subject_investment_period | — | CHARACTER | 8 | 不必填 | —投资经历 | subject_investment_experience | — | CHARACTER | 256 | 不必填 | —籍贯 | subject_native_place | — | CHARACTER | 32 | 不必填 | —省份 | subject_province | 符合GB/T 2260规定 | CHARACTER | 32 | 不必填 | —城市 | subject_city | 符合GB/T 2260规定 | CHARACTER | 32 | 不必填 | —

## A.2 账户模型设计

## A.2.1 账户基本信息

账户基本信息包括账户所属主体引用、开户机构主体引用、账号、账户类型、账户用途、账户状态、账户信息维护时间等字段数据类型，应满足表A.13的要求。

表 A.13 账户基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明账户所属主体引用 | account_subject_ref | — | CHARACTER | 256 | 必填 | —开户机构主体引用 | account_depository_ref | — | CHARACTER | 256 | 必填 | —账号 | account_number | — | CHARACTER | 64 | 不必填 | —账户类型 | account_type | — | NUMBER | — | 必填 | 枚举_账户类型账户用途 | account_purpose | 以数组形式添加:[1,2,3] | 整型数组 | — | 必填 | 枚举_账户用途账户状态 | account_status | — | NUMBER | — | 必填 | 枚举_账户状态账户信息维护时间 | account_create_time | — | TIME | ‘T’HH:mm:ssX | 必填 | —

## A.2.2 账户生命周期信息

## A.2.2.1 开户信息

开户信息包括账户创建日期、账户开户日期、账户开户文件、开户代理人姓名、开户代理人电话等字段数据类型，应满足表A.14的要求。

表 A.14 开户信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明账户创建日期 | account_establish_date | — | DATE | 10 | 不必填 | —账户开户日期 | account_open_date | — | DATE | 10 | 不必填 | —账户开户文件 | account_open_doc | 主体申请开户凭证(含委托)开户机构开户确认凭证 | 文件对象数组 | — | 不必填 | —开户代理人姓名 | account_open_agency_name | — | CHARACTER | 512 | 不必填 | —开户代理人电话 | account_open_agency_phone | — | CHARACTER | 512 | 不必填 | —

## A.2.2.2 销户信息

销户信息包括账户销户日期、账户销户文件、销户代理人姓名、销户代理人电话等字段数据类型，应满足表A.15的要求。

表 A.15 销户信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明账户销户日期 | account_close_date | — | DATE | 10 | 不必填 | —账户销户文件 | account_close_doc | 账户主体申请凭证(含委托)开户机构确认凭证 | 文件对象数组 | — | 不必填 | —销户代理人姓名 | account_closing_agent_name | — | CHARACTER | 512 | 不必填 | —销户代理人电话 | account_closing_agent_contact_number | — | CHARACTER | 512 | 不必填 | —

## A.2.2.3 冻结信息

冻结信息包括账户冻结日期、账户冻结文件、冻结申请方名称、冻结事由描述等字段数据类型，应满足表A.16的要求。

表 A.16 冻结信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明账户冻结日期 | account_frozen_date | — | DATE | 10 | 不必填 | —账户冻结文件 | account_frozen_doc | 股权冻结执行通知书或其他 | 文件对象数组 | — | 不必填 | —冻结申请方名称 | account_frozen_applicant_name | — | CHARACTER | 512 | 不必填 | —冻结事由描述 | account_frozen_event_description | 300字以内描述 | CHARACTER | 1024 | 不必填 | —

## A.2.2.4 解冻信息

解冻信息包括账户解冻日期、账户解冻文件、解冻申请方名称、解冻事由描述等字段数据类型，应满足表A.17的要求。

表 A.17 解冻信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明账户解冻日期 | account_thaw_date | — | DATE | 10 | 不必填 | —账户解冻文件 | account_thaw_doc | — | 文件对象数组 | — | 不必填 | —解冻申请方名称 | account_thaw_applicant_name | — | CHARACTER | 512 | 不必填 | —解冻事由描述 | account_thaw_event_description | 300字以内描述 | CHARACTER | 1024 | 不必填 | —

## A.2.3 账户关联信息

账户关联信息包括关联关系、关联账户对象引用等字段数据类型，应满足表A.18的要求。

表 A.18 账户关联信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明关联关系 | account_association | — | NUMBER | — | 不必填 | 枚举_关联关系关联账户对象引用 | account_associated_account_ref | 资金账户关联证券账户对象引用或游客账户关联的证券账户对象引用 | CHARACTER | 256 | 不必填 | —

## A.3 产品模型设计

## A.3.1 基本信息

## A.3.1.1 产品基本信息

产品基本信息包括产品交易场所类别、交易场所主体引用、交易场所主体名称、交易场所板块名称、非公开发行主体引用、非公开发行主体名称、非公开发行主体类型、产品代码、产品全称、产品简称、产品功能、产品类型、最大账户数量、信息披露方式、产品规模单位、产品规模币种、产品规模总额、浏览范围、联系人、联系信息、备注、产品信息维护时间等字段数据类型，应满足表A.19的要求。

表 A.19 产品基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明产品交易场所类别 | product_trading_market_category | — | NUMBER | — | 必填 | 枚举_交易场所类别交易场所主体引用 | product_mark_et_subject_ref | — | CHARACTER | 256 | 必填 | —交易场所主体名称 | product_mark_et_subject_name | — | CHARACTER | 512 | 必填 | —交易场所板块名称 | product_plate_trading_name | — | CHARACTER | 512 | 不必填 | —非公开发行主体引用 | product_non_public_issuer_subject_ref | — | CHARACTER | 256 | 必填 | —非公开发行主体名称 | product_non_public_issuer_name | — | CHARACTER | 512 | 必填 | —非公开发行主体类型 | product_non_public_issuer_type | — | NUMBER | — | 不必填 | 枚举_非公开发行方类型产品代码 | product_code | 转板产品非必填 | CHARACTER | 128 | 不必填 | —产品全称 | product_name | — | CHARACTER | 128 | 必填 | —产品简称 | product_name_abbreviation | — | CHARACTER | 64 | 不必填 | —产品功能 | product_type_function | — | NUMBER | — | 不必填 | 枚举_产品功能产品类型 | product_type | 转板产品非必填 | NUMBER | — | 不必填 | 枚举_产品类型最大账户数量 | product_account_number_max | — | NUMBER | — | 不必填 | —信息披露方式 | product_info_disclosure_way | — | NUMBER | — | 不必填 | 枚举_信息披露方式产品规模单位 | product_scale_unit | 有限责任公司股权挂牌转让,为货币价值 | NUMBER | — | 不必填 | 枚举_产品规模单位产品规模币种 | product_scale_currency | 符合GB/T 12406规定 | CHARACTER | 16 | 不必填 | 枚举_币种类型产品规模总额 | product_scale | — | DECIMAL | — | 不必填 | —浏览范围 | product_customer_browsing_right | — | NUMBER | — | 不必填 | 枚举_非公开发行范围联系人 | product_issuer_contact_person | 个人或机构中文名称 | CHARACTER | 512 | 不必填 | —联系信息 | product_issuer_contact_info | 电话/邮箱/地址 | CHARACTER | 512 | 不必填 | —备注 | product_remark | — | CHARACTER | 1024 | 不必填 | —产品信息维护时间 | product_create_time | — | TIME | 20 | 必填 | —

## A.3.1.2 服务方信息

## A.3.1.2.1 服务方基本信息

服务方基本信息包括服务方分类、服务方主体引用、服务方主体名称等字段数据类型，应满足表A.20的要求。

表 A.20 服务方基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明服务方分类 | service_provider_type | — | NUMBER | — | 不必填 | 枚举_服务方分类服务方主体引用 | service_provider_subject_ref | — | CHARACTER | 256 | 不必填 | —服务方主体名称 | service_provider_name | — | CHARACTER | 512 | 不必填 | —

## A.3.1.2.2 服务方收费

服务方收费包括收费币种、收费金额等字段数据类型，应满足表A.21的要求。

表 A.21 服务方收费

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明收费币种 | service_provider_type | 符合 GB/T 12406 规定 | CHARACTER | 16 | 不必填 | 枚举_币种类型收费金额 | service_provider_charge_amount | — | DECIMAL | 18,4 | 不必填 | —

## A.3.1.2.3 增信信息

增信信息包括增信方性质、增信方式等字段数据类型，应满足表A.22的要求。

表 A.22 增信信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明增信方性质 | product_credit_enhancement_party_property | — | NUMBER | — | 不必填 | 枚举_增信方性质增信方式 | product_credit_enhancement_method | — | NUMBER_ARRAY | — | 不必填 | 枚举_增信方式

## A.3.1.3 产品文件信息

产品文件信息包括审查意见书、发行文件、其他产品文件等字段数据类型，应满足表A.23的要求。

表 A.23 产品文件信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明审查意见书 | product_examine_opinion_book | — | 文件对象数组 | — | 不必填 | —发行文件 | product_released_document | — | 文件对象数组 | — | 不必填 | —其他产品文件 | product_issue_doc | — | 文件对象数组 | — | 不必填 | —

## A.3.2 产品标的信息

## A.3.2.1 资金用途信息

资金用途信息包括资金用途类型、资金用途子类、资金用途描述、资金用途说明文件清单等字段数据类型，应满足表A.24的要求。

表 A.24 资金用途信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明资金用途类型 | product_fund_use_type | — | NUMBER | — | 不必填 | 枚举_资金用途类型资金用途子类 | product_fund_sub_category | — | NUMBER | — | 不必填 | 枚举_资金用途子类资金用途描述 | product_description_fund_use | — | CHARACTER | 512 | 不必填 | —资金用途说明文件清单 | product_document_describing_funds | — | 文件对象数组 | — | 不必填 | —

## A.3.2.2 经营用途信息

经营用途信息包括经营用途名称、经营用途详情、经营用途说明文件清单等字段数据类型，应满足表A.25的要求。

表 A.25 经营用途信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明经营用途名称 | product_business_purpose_name | — | CHARACTER | 32 | 不必填 | —经营用途详情 | product_business_purpose_details | — | CHARACTER | 512 | 不必填 | —经营用途说明文件清单 | product_business_purpose_documents | — | 文件对象数组 | — | 不必填 | —

## A.3.2.3 投资组合信息

投资组合信息包括投资产品类型、投资比例范围、投资产品详情、投资产品详情说明文件清单等字段数据类型，应满足表A.26的要求。

表 A.26 投资组合信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明投资产品类型 | product_investment_product_type | — | NUMBER | — | 不必填 | 枚举_投资产品类型投资比例范围 | product_investment_proportion_range | — | DECIMAL | — | 不必填 | —投资产品详情 | product_Investment_product_details | — | CHARACTER | 512 | 不必填 | —投资产品详情说明文件清单 | product_detailed_description_document | — | 文件对象数组 | — | 不必填 | —

## A.3.3 非公开发行信息

## A.3.3.1 非公开发行基本信息

非公开发行基本信息包括非公开发行成功日期这一个字段数据类型，应满足表A.27的要求。

表 A.27 非公开发行基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明非公开发行成功日期 | product_release_date | — | DATE | — | 不必填 | —

## A.3.3.2 备案信息

备案信息包括备案许可类型、备案日期、备案文件、备案审核通知文件、备案说明信息等字段数据类型，应满足表A.28的要求。

表 A.28 备案信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明备案许可类型 | product_license_type | — | NUMBER | — | 不必填 | 枚举_备案许可类型备案日期 | product_filing_date | — | DATE | 10 | 不必填 | —备案文件 | product_filing_doc | — | 文件对象数组 | — | 不必填 | —备案审核通知文件 | product_filing_examine_doc | — | 文件对象数组 | — | 不必填 | —备案说明信息 | product_filing_documentation | — | TEXT | — | 不必填 | —

## A.3.3.3 私募股权非公开发行信息

私募股权非公开发行信息包括非公开发行范围、非公开发行类型、非公开发行股份类别、非公开发行说明信息、非公开发行价格、非公开发行价格定价标准、非公开发行前股数、非公开发行后股数、非公开发行后总市值、半年净利润、全年净利润、实际募集规模、募集开始日期、募集结束日期、非公开发行前注册资本、非公开发行后注册资本、实缴股数、认缴股数、无限售股数、限售股数等字段数据类型，应满足表A.29的要求。

表 A.29 私募股权非公开发行信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明非公开发行范围 | product_not_public_issue_scope | — | NUMBER | — | 不必填 | 枚举_非公开发行范围非公开发行类型 | product_not_public_issue_type | — | NUMBER | — | 不必填 | 枚举_非公开发行类型非公开发行股份类别 | product_shares_issued_class | 以数组形式添加:[1,2,3] | 整型数组 | — | 必填,可多选 | 枚举_非公开发行股份类别非公开发行说明信息 | not_public_release_note_information | — | TEXT | — | 不必填 | —非公开发行价格 | product_not_public_issue_price | — | DECIMAL | — | 不必填 | —非公开发行价格定价标准 | product_not_public_issue_price_method | — | TEXT | — | 不必填 | —非公开发行前股数 | product_not_public_before_authorized_shares | — | NUMBER | — | 不必填 | —非公开发行后股数 | product_not_public_after_authorized_shares | — | NUMBER | — | 不必填 | —非公开发行后总市值 | product_not_public_after_issue_market_value | — | DECIMAL | — | 不必填 | —半年净利润 | product_net_profit | — | DECIMAL | — | 不必填 | —全年净利润 | product_annual_net_profit | — | DECIMAL | — | 不必填 | —实际募集规模 | product_actual_raising_scale | — | DECIMAL | — | 不必填 | —募集开始日期 | product_raising_start_time | — | DATE | 10 | 不必填 | —募集结束日期 | product_raising_end_time | — | DATE | 10 | 不必填 | —非公开发行前注册资本 | product_not_public_registered_capital_before_issuance | — | DECIMAL | — | 不必填 | —非公开发行后注册资本 | product_not_public_registered_capital_issuance | — | DECIMAL | — | 不必填 | —实缴股数 | product_paid_shares | — | NUMBER | — | 不必填 | —认缴股数 | product_shares_subscribed_number | — | NUMBER | — | 不必填 | —无限售股数 | product_unlimited_sales_number_shares | — | NUMBER | — | 不必填 | —限售股数 | product_restricted_shares_number | — | NUMBER | — | 不必填 | —

## A.3.3.4 可转债/合规发行的其他债券品种发行信息

## A.3.3.4.1 可转债/合规发行的其他债券品种发行基本信息

可转债/合规发行的其他债券品种发行基本信息包括非公开发行范围、债权期限单位、债券期限、备案金额、是否分期非公开发行、票面利率下限、票面利率上限、分期期数、首期非公开发行金额、首期比例、首期利率、计息方式、计息方式备注、兑付方式、是否兑付完成、兑付方式备注、已兑付笔数、存量笔数、是否指定还款日、指定还款日、担保措施及方式、转股条件、转股价格的确定方式、转股约定价格、转股约定时间、转股期限、是否逾期、是否违约、违约开始时间、违约金额、赎回条款、非公开发行价格、产品面值、认购单位基数、非公开发行成功比例、募集资金划转条件、是否可转让、最大持有人数、认购上限份数、认购下限份数、赎回及回售条款、产品终止条件、存续期限、控制权变更调整、转换溢价、参考股价、实际募集规模、募集开始日期、募集结束日期、起息日期、到期日期、兑付金额、首次付息日期、非公开发行方主体信用评级、增信机构主体评级、担保安排、回售安排、股东禁售期限、债务重整、债务重组（包括展期）等字段数据类型，应满足表 A.30 的要求。

表 A.30 可转债/合规发行的其他债券品种发行基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明非公开发行范围 | product_scope_not_public_issue | — | NUMBER | — | 不必填 | 枚举_非公开发行范围债权期限单位 | product_bond_duration_unit | — | NUMBER | — | 不必填 | 枚举_债权期限单位债券期限 | product_bond_duration | — | NUMBER | — | 不必填 | —备案金额 | product_filing_amount | — | DECIMAL | — | 不必填 | —是否分期非公开发行 | product_not_public_issue_by_stages | — | BOOLEAN | — | 不必填 | —票面利率下限 | product_bond_interest_rate_floor | 票面利率上限/下限、首期比例、首期利率为百分比(%) | FLOAT | — | 不必填 | —票面利率上限 | product_bond_interest_rate_cap | 分期非公开发行时选择,票面利率上限/下限、首期比例、首期利率为百分比(%) | FLOAT | — | 不必填 | —分期期数 | product_staging_frequency | 分期非公开发行时选择,票面利率上限/下限、首期比例、首期利率为百分比(%) | NUMBER | — | 不必填 | —首期非公开发行金额 | product_initial_not_public_issue_amount | 分期非公开发行时选择,票面利率上限/下限、首期比例、首期利率为百分比(%) | DECIMAL | — | 不必填 | —首期比例 | product_initial_ratio | 分期非公开发行时选择,票面利率上限/下限、首期比例、首期利率为百分比(%) | FLOAT | — | 不必填 | —首期利率 | product_initial_interest_rate | 分期非公开发行时选择,票面利率上限/下限、首期比例、首期利率为百分比(%) | FLOAT | — | 不必填 | —计息方式 | product_interest_calculation_method | — | NUMBER | — | 不必填 | 枚举_计息方式计息方式备注 | product_interest_calculation_method_remarks | 计息方式为其他时手动填写 | CHARACTER | 64 | 不必填 | —兑付方式 | product_payment_method | — | NUMBER | — | 不必填 | 枚举_兑付方式是否兑付完成 | product_payment_status | — | BOOLEAN | — | 不必填 | —兑付方式备注 | product_payment_method_remarks | 兑付方式为其他时手动填写 | CHARACTER | 64 | 不必填 | —已兑付笔数 | product_cashhed_count | — | NUMBER | — | 不必填 | —存量笔数 | product_stock_count | — | NUMBER | — | 不必填 | —是否指定还款日 | product_is_appoint_repayment_date | — | BOOLEAN | — | 不必填 | —指定还款日 | product_appoint_repayment_date | 指定还款日时填写 | DATE | 10 | 不必填 | —担保措施及方式 | product_guarantee_measure | — | TEXT | — | 不必填 | —转股条件 | product_convertingshares_condition | — | TEXT | — | 不必填 | —转股价格的确定方式 | product_convertingshares_price_mode | — | TEXT | — | 不必填 | —转股约定价格 | product_agreed_convertingshares_price | — | DECIMAL | — | 不必填 | —转股约定时间 | product_agreed_convertingshares_time | — | DATE | 10 | 不必填 | —转股期限 | product_convertingshares_term | — | TEXT | — | 不必填 | —是否逾期 | product_if_overdue | — | BOOLEAN | — | 不必填 | —是否违约 | product_if_default | — | BOOLEAN | — | 不必填 | —违约开始时间 | product_defa ult_start_time | — | DATE | — | 不必填 | —违约金额 | product_defa ult_amount | — | DECIMAL | — | 不必填 | —赎回条款 | product_redemption | — | TEXT | — | 不必填 | —非公开发行价格 | product_not_public_issue_price | — | DECIMAL | — | 不必填 | —产品面值 | product_face_value | — | DECIMAL | — | 不必填 | —认购单位基数 | product_subcription_base | — | NUMBER | — | 不必填 | —非公开发行成功比例 | product_succ essful_not_public_releas e_proportion | 非公开发行成功比例为百分比(%) | FLOAT | — | 不必填 | —募集资金划转条件 | product_fund_raising_conversion_condition | — | TEXT | — | 不必填 | —是否可转让 | product_is_make_over | — | BOOLEAN | — | 不必填 | —最大持有人数 | product_number_of_holders_max | — | NUMBER | — | 不必填 | —认购上限份数 | product_subscription_upper_limit | — | NUMBER | — | 不必填 | —认购下限份数 | product_subcription_lower_limit | — | NUMBER | — | 不必填 | —赎回及回售条款 | product_redemption_clause | — | TEXT | — | 不必填 | —产品终止条件 | product_termination_conditions | — | CHARACTER | 2048 | 不必填 | —存续期限 | product_duration | — | CHARACTER | 128 | 不必填 | —控制权变更调整 | product_adjustment_chang e_control | — | CHARACTER | 1024 | 不必填 | —转换溢价 | product_conversion_premium | — | DECIMAL | — | 不必填 | —参考股价 | product_conversion_price_ref | — | DECIMAL | — | 不必填 | —实际募集规模 | product_actual_issue_size | — | DECIMAL | — | 不必填 | —募集开始日期 | product_raising_start_date | — | DATE | 10 | 不必填 | —募集结束日期 | product_raising_end_date | — | DATE | 10 | 不必填 | —起息日期 | product_start_date | — | DATE | 10 | 不必填 | —到期日期 | product_due_date | — | DATE | 10 | 不必填 | —兑付金额 | product_amount_cashhed | — | DECIMAL | — | 不必填 | —首次付息日期 | product_first_interest_payment_date | — | DATE | 10 | 不必填 | —非公开发行方主体信用评级 | product_not_public_issuer_credit_rating | — | NUMBER | — | 不必填 | 枚举_主体信用评级增信机构主体评级 | product_credit_enhancement_agency_credit_rating | — | NUMBER | — | 不必填 | 枚举_主体信用评级担保安排 | product_guarantee_arrangement | — | CHARACTER | 2048 | 不必填 | —回售安排 | product_repo_arrangement | — | CHARACTER | 2048 | 不必填 | —股东禁售期限 | product_lockup | — | CHARACTER | 128 | 不必填 | —债务重整 | product_debt_reforming | — | CHARACTER | 2048 | 不必填 | —债务重组(包括展期) | product_debt_restructuring | (包括以资产清偿债务、将债务转为权益工具、调整债务本金、改变债务利息、变更还款期限、修改其他条款),前述条款单一方式或组合方式 | NUMBER | — | 不必填 | 枚举_债务重组

## A.3.3.4.2 逾期信息

逾期信息包括逾期期数、逾期开始时间、逾期金额等字段数据类型，应满足表A.31的要求。

表 A.31 逾期信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明逾期期数 | product_overdue_period | 每次募集成功生成一个唯一信息标识,标识本次募集信息,不同于产品对象标识 | NUMBER | — | 不必填 | —逾期开始时间 | product_overdue_start_time | — | DATE | — | 不必填 | —逾期金额 | product_overdue_amount | — | DECIMAL | — | 不必填 | —

## A.3.4 转让信息

## A.3.4.1 转让状态信息

转让状态信息包括转让状态这一个字段数据类型，应满足表A.32的要求。

表 A.32 转让状态信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转让状态 | product_transfer_status | — | NUMBER | — | 不必填 | 枚举_转让状态

## A.3.4.2 挂牌信息

挂牌信息包括转让范围、机构持有人允许转让给个人、转让锁定天数、转让发布有效天数、产品风险级别、转让单位基数、挂牌代码、挂牌日期、挂牌备注信息等字段数据类型，应满足表A.33的要求。

表 A.33 挂牌信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转让范围 | product_transfer_scope | — | NUMBER | — | 不必填 | 枚举_转让范围机构持有人允许转让给个人 | product_transfer_permission_institution_to_individual | — | BOOLEAN | — | 不必填 | —转让锁定天数 | product_transfer_lockup_days | — | NUMBER | — | 不必填 | —转让发布有效天数 | product_transfer_validity | — | NUMBER | — | 不必填 | —产品风险级别 | product_risk_level | — | CHARACTER | 512 | 不必填 | —转让单位基数 | product_transfer_unit | — | NUMBER | — | 不必填 | —挂牌代码 | product_listing_code | 可以与产品代码相同 | CHARACTER | 64 | 不必填 | —挂牌日期 | product_listing_date | — | DATE | 10 | 不必填 | —挂牌备注信息 | product_listing_remarks | 500字以内描述文字 | CHARACTER | 2048 | 不必填 | —

## A.3.4.3 摘牌信息

摘牌信息包括摘牌日期、摘牌类型、摘牌原因、摘牌备注信息等字段数据类型，应满足表A.34的要求。

表 A.34 摘牌信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明摘牌日期 | product_delisting_date | — | DATE | 10 | 不必填 | —摘牌类型 | product_delisting_type | — | NUMBER | — | 不必填 | 枚举_摘牌类型摘牌原因 | product_delisting_reason | — | NUMBER | — | 不必填 | 枚举_摘牌原因摘牌备注信息 | product_delisting_remarks | — | TEXT | — | 不必填 | —

## A.3.5 托管信息

托管信息包括托管登记日期、托管文件、托管备注信息、解除托管登记日期、解除托管文件、解除托管备注信息等字段数据类型，应满足表A.35的要求。

表 A.35 托管信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明托管登记日期 | product_custodian_registration_date | — | DATE | 10 | 不必填 | —托管文件 | product_custodian_documents | 1、账户主体申请凭证(含委托)2、开户机构确认凭证 | 文件对象数组 | — | 不必填 | —托管备注信息 | product_custodian_notes | — | TEXT | — | 不必填 | —解除托管登记日期 | product_escrow_deregistration_date | — | DATE | 10 | 不必填 | —解除托管文件 | product_escrow_deregistration_document | 1、账户主体申请凭证(含委托)2、开户机构确认凭证 | 文件对象数组 | — | 不必填 | —解除托管备注信息 | product_escrow_deregistration_remarks | — | TEXT | — | 不必填 | —

## A.3.6 服务状态信息

## A.3.6.1 服务基本信息

服务基本信息包括服务状态、服务文件、服务开始时间、服务结束时间等字段数据类型，应满足表A.36的要求。

表 A.36 服务基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明服务状态 | product_service_status | — | NUMBER | — | 不必填 | 枚举_服务状态服务文件 | product_service_documents | — | 附件对象数组 | — | 不必填 | —服务开始时间 | product_service_status_start_date | — | DATE | — | 不必填 | —服务结束时间 | product_service_status_end_date | — | DATE | — | 不必填 | —

## A.3.6.2 停止服务信息

## A.3.6.2.1 转板信息

转板信息包括转板市场这一个字段数据类型，应满足表A.37的要求。

表 A.37 转板信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转板市场 | product_transfer_board_market | — | NUMBER | — | 不必填 | 枚举_市场类型

## A.3.6.2.2 收购信息

收购信息包括收购公司名称、收购公司统一编码、收购公司所在市场等字段数据类型，应满足表A.38的要求。

表 A.38 收购信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明收购公司名称 | product_acquisition_company_name | — | CHARACTER | 256 | — | —收购公司统一编码 | product_acquisition_company_code | — | CHARACTER | 32 | — | —收购公司所在市场 | product_acquisition_company_market | — | NUMBER | — | — | 枚举_市场类型

## A.4 转让报告模型设计

## A.4.1 转让基本信息

## A.4.1.1 基本信息描述

基本信息描述包括交易场所类别、转让类型、转让方式、转让描述信息、转让信息维护时间等字段数据类型，应满足表A.39的要求。

表 A.39 基本信息描述

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明交易场所类别 | transaction_market_type | — | NUMBER | — | 必填 | 枚举_交易场所类别转让类型 | transfer_type | 非交易过户是指协议转让、继承、赠与、依法进行的财务分割、法人资格丧失等情形所涉及的证券过户 | NUMBER | — | 必填 | 枚举_转让类型转让方式 | transfer_method | — | NUMBER | — | 必填 | 枚举_转让协议类型转让描述信息 | transfer_description | 300字以内描述 | CHARACTER | 1024 | 不必填 | —转让信息维护时间 | transfer_create_time | — | TIME | ‘T’HH:mm:ssX | 必填 | —

## A.4.1.2 转让资产信息

## A.4.1.2.1 交易资产托管状态

交易资产托管状态包括资产托管状态这一个字段数据类型，应满足表A.40的要求。

表 A.40 交易资产托管状态

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明资产托管状态 | transaction_product_custody_status | — | NUMBER | — | 必填 | 枚举_资产托管状态

## A.4.1.2.2 已托管交易资产转让

已托管交易资产转让包括转让产品引用这一个字段数据类型，应满足表A.41的要求。

表 A.41 已托管交易资产转让

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转让产品引用 | transfer_custody_product_ref | 转让场所类别为1,必填 | CHARACTER | 256 | 不必填 | —

## A.4.1.2.3 未托管交易资产转让

未托管交易资产转让包括转让资产名称、转让资产发行主体引用、转让资产发行主体名称、转让资产类型、转让资产规模单位、转让资产规模币种、转让资产规模总额、转让资产文件、转让资产描述信息等字段数据类型，应满足表A.42的要求。

表 A.42 未托管交易资产转让

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转让资产名称 | transfer_product_name | 交易场所类别不为1 | CHARACTER | 128 | 不必填 | —转让资产发行主体引用 | transfer_product_issuer_ref | 交易场所类别为0时,选填 | CHARACTER | 256 | 不必填 | —转让资产发行主体名称 | transfer_product_issuer_name | 交易场所类别为0时,选填 | CHARACTER | 512 | 不必填 | —转让资产类型 | transferproduct_asset_type | 交易场所类别不为1,必填 | NUMBER | — | 不必填 | 枚举_转让资产类型转让资产规模单位 | transfer_product_asset_unit | — | NUMBER | — | 不必填 | 枚举_产品规模单位转让资产规模币种 | transfer_product_asset_currency | 符合GB/T 12406规定 | CHARACTER | 16 | 不必填 | 枚举_币种类型转让资产规模总额 | transfer_product_asset_value | — | DECIMAL | — | 不必填 | —转让资产文件 | transfer_product_asset_doc | — | 文件对象数组 | — | 不必填 | —转让资产描述信息 | transfer_product_decription | — | CHARACTER | 512 | 不必填 | —

## A.4.2 转让成交信息

## A.4.2.1 成交内容信息

成交内容信息包括转让成交流水号、成交币种、成交价格、成交数量、成交时间、转让成交描述信息、资金来源等字段数据类型，应满足表A.43的要求。

表 A.43 成交内容信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转让成交流水号 | transfer_series_number | — | CHARACTER | 64 | 不必填 | —成交币种 | transfer_settlement_currency | 符合 GB/T 12406 规定 | CHARACTER | 16 | 不必填 | 枚举_币种类型成交价格 | transfer_settlement_price | — | DECIMAL | — | 不必填 | —成交数量 | transfer_settlement_quantity | — | NUMBER | — | 不必填 | —成交时间 | transfer_settlement_time | — | TIME | 10‘T’HH:mm:ssX | 不必填 | —转让成交描述信息 | transfer_settlement_description | — | CHARACTER | 512 | 不必填 | —资金来源 | transfer_settlement_fund_source | 枚举 | NUMBER | — | 不必填 | 枚举_资金来源

## A.4.2.2 融资类转让成交方信息

融资类转让成交方信息包括非公开发行方主体引用、非公开发行方名称、投资方主体引用、投资方名称等字段数据类型，应满足表A.44的要求。

表 A.44 融资类转让成交方信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明非公开发行方主体引用 | transaction_issuer_ref | — | CHARACTER | 256 | 不必填 | —非公开发行方名称 | transaction_issuer_name | 为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —投资方主体引用 | transaction_investor_ref | — | CHARACTER | 256 | 不必填 | —投资方名称 | transaction_investor_name | 为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —

## A.4.2.3 其他交易类型的转让成交方信息

其他交易类型的转让成交方信息包括原持有方主体引用、原持有方名称、对手方主体引用、对手方名称等字段数据类型，应满足表A.45的要求。

表 A.45 其他交易类型的转让成交方信息

中文名称 | 英文名称 | 详细-说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明原持有方主体引用 | transaction_investor_original_ref | — | CHARACTER | 256 | 不必填 | —原持有方名称 | transaction_investor_original_name | 为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —对手方主体引用 | transaction_investor_counterparty_ref | — | CHARACTER | 256 | 不必填 | —对手方名称 | transaction_investor_counterparty_name | 为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —

## A.4.2.4 成交核验信息

成交核验信息包括委托文件、成交文件等字段数据类型，应满足表A.46的要求。

表 A.46 成交核验信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明委托文件 | transaction_orderplacing_verification_doc | — | 文件对象数组 | — | 不必填 | —成交文件 | transaction_verification_doc | — | 文件对象数组 | — | 不必填 | —

## A.4.3 交易中介信息

交易中介信息包括中介类型、中介机构主体引用、中介机构服务描述、中介机构名称、中介机构收费币种、中介机构收费金额等字段数据类型，应满足表A.47的要求。

表 A.47 交易中介信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明中介类型 | transaction_intermediary_type | — | NUMBER | — | 不必填 | 枚举_中介类型中介机构主体引用 | transaction_intermediary_subject_ref | — | CHARACTER | 256 | 不必填 | —中介机构服务描述 | transaction_intermediary_description | 200字以内描述 | CHARACTER | 512 | 不必填 | —中介机构名称 | transaction_intermediary_name | — | CHARACTER | 512 | 不必填 | —中介机构收费币种 | transaction_intermediary_charge_currency | 符合GB/T 12406规定交易资产规模单位为2 | CHARACTER | 16 | 不必填 | 枚举_币种类型中介机构收费金额 | transaction_intermediary_charge_amount | — | DECIMAL | 18,6 | 不必填 | —

## A.5 登记模型设计

## A.5.1 登记基本信息

登记基本信息包括登记对象类型、登记事项类型等字段数据类型，应满足表A.48的要求。

表 A.48 登记基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明登记对象类型 | register_object_type | — | NUMBER | — | 必填 | 枚举_登记对象类型登记事项类型 | register_event_type | — | NUMBER | — | 必填 | 枚举_登记事项类型

## A.5.2 权利登记

## A.5.2.1 权利基本信息

## A.5.2.1.1 权利登记基本信息描述

权利登记基本信息描述包括登记流水号、登记时间、登记主体引用、登记托管企业主体引用、登记主体类型、登记账户引用、登记权利类型、权利登记单位、登记币种、转让报告引用、登记产品引用、登记描述信息、登记信息维护时间、登记确权状态、代持状态、经办人姓名、经办人电话、经办人传真、经办人邮件等字段数据类型，应满足表A.49的要求。

表 A.49 权利登记基本信息描述

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明登记流水号 | register_serial_number | — | CHARACTER | 64 | 不必填 | —登记时间 | register_time | — | TIME | ‘T’HH:mm:ssX | 必填 | —登记主体引用 | register_subject_ref | — | CHARACTER | 256 | 必填 | —登记托管企业主体引用 | register_esc_row_company_subject_ref | — | CHARACTER | 256 | 不必填 | —登记主体类型 | register_subject_type | — | NUMBER | — | 必填 | 枚举_主体类型登记账户引用 | register_subject_account_ref | — | CHARACTER | 256 | 必填 | —登记权利类型 | register_asset_type | — | NUMBER | — | 必填 | 枚举_登记权利类型权利登记单位 | register_asset_unit | — | NUMBER | — | 必填 | 枚举_权利登记单位登记币种 | register_asset_currency | 符合GB/T12406规定 | CHARACTER | 18 | 必填 | 枚举_币种类型转让报告引用 | register_transactionaction_ref | 登记事项类型为2转让登记,必填 | CHARACTER | 256 | 不必填 | —登记产品引用 | register_product_ref | 登记事项类型为1托管登记,必填;为2转让登记,选填 | CHARACTER | 256 | 不必填 | —登记描述信息 | register_description | — | CHARACTER | 1024 | 不必填 | —登记信息维护时间 | register_create_time | — | TIME | ‘T’HH:mm:ssX | 必填 | —登记确权状态 | register_autentic_right_recognition_status | — | NUMBER | — | 不必填 | 枚举_登记确权状态代持状态 | register_entrustment_status | — | NUMBER | — | 不必填 | 枚举_代持状态经办人姓名 | register_operator_name | — | CHARACTER | 512 | 不必填 | —经办人电话 | register_operator_contact_number | — | CHARACTER | 512 | 不必填 | —经办人传真 | register_operator_fax | — | CHARACTER | 512 | 不必填 | —经办人邮件 | register_operator_email | — | CHARACTER | 512 | 不必填 | —

## A.5.2.1.2 确权记录

确权记录包括登记确权日期、确权方式、确权方主体引用、确权方主体名称、确权代理方主体引用、确权代理方主体名称、确权文件、确权描述信息等字段数据类型，应满足表A.50的要求。

表 A.50 确权记录

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明登记确权日期 | register_authentic_right_recognition_date | — | DATE | 10 | 不必填 | —确权方式 | register_right_recognition_mode | — | NUMBER | — | 不必填 | 枚举_确权方式确权方主体引用 | register_right_recognition_subject_ref | — | CHARACTER | 256 | 不必填 | —确权方主体名称 | register_right_recognition_subject_name | 确权方为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —确权代理方主体引用 | register_right_recognition_agent_subject_ref | — | CHARACTER | 256 | 不必填 | —确权代理方主体名称 | register_right_recognition_agent_subject_name | 确权代理方为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —确权文件 | register_right_recognition_doc | — | 文件对象数组 | — | 不必填 | —确权描述信息 | register_right_recognition_description | — | CHARACTER | 1024 | 不必填 | —

## A.5.2.1.3 代持信息描述

代持信息描述包括代持份额、实际持有人主体引用、实际持有人名称、实际持有人证件类型（个人）、实际持有人证件号码（个人）、实际持有人证件类型及号码（机构）等字段数据类型，应满足表A.51的要求。

表 A.51 代持信息描述

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明代持份额 | register_entrusting_share | — | DECIMAL | 18,6 | 不必填 | —实际持有人主体引用 | register_actual_contributor_subject_ref | 主体引用和后面三项信息可选其中一种,优先主体引用 | CHARACTER | 256 | 不必填 | —实际持有人名称 | register_actual_contributor_name | — | CHARACTER | 512 | 不必填 | —实际持有人证件类型(个人) | register_personal_actual_contributor_id_type | — | NUMBER | — | 不必填 | 枚举_个人身份证件类型实际持有人证件号码(个人) | register_personal_actual_contributor_id_number | — | CHARACTER | 512 | 不必填 | —实际持有人证件类型及号码(机构) | register_enterprise_actual_contributor_id | 同机构主体 | OBJET_SET | — | 不必填 | 枚举_机构代码类型

## A.5.2.1.4 可用登记

可用登记包括可用变动额、变动前可用余额、变动后可用余额等字段数据类型，应满足表A.52的要求。

表 A.52 可用登记

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明可用变动额 | register_asset_balance_change | 可以是正负值 | DECIMAL | 18,6 | 不必填 | —变动前可用余额 | register_asset_balance_before | — | DECIMAL | 18,6 | 不必填 | —变动后可用余额 | register_asset_balance_after | — | DECIMAL | 18,6 | 不必填 | —

## A.5.2.1.5 质押登记

质押登记包括质押变动额、当前质押余额、变动后质押余额等字段数据类型，应满足表A.53的要求。

表 A.53 质押登记

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明质押变动额 | register_pledge_balance_change | 可以是正负值 | DECIMAL | 18,6 | 不必填 | —当前质押余额 | register_pledge_balance_before | — | DECIMAL | 18,6 | 不必填 | —变动后质押余额 | register_plged_balance_after | — | DECIMAL | 18,6 | 不必填 | —

## A.5.2.1.6 冻结登记

冻结登记包括冻结变动额、当前冻结余额、冻结后余额、冻结/解冻文件、冻结/解冻说明信息等字段数据类型，应满足表A.54的要求。

表 A.54 冻结登记

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明冻结变动额 | register_frozen_balance_change | 可以是正负值 | DECIMAL | 18,6 | 不必填 | —当前冻结余额 | register_frozen_balance | — | DECIMAL | 18,6 | 不必填 | —冻结后余额 | register_frozen_balance_after | — | DECIMAL | 18,6 | 不必填 | —冻结/解冻文件 | register_thaw_doc | — | 文件对象数组 | — | 不必填 | —冻结/解冻说明信息 | register_thaw_description | — | TEXT | — | 不必填 | —

## A.5.2.1.7 状态信息描述

状态信息描述包括持有状态、持有状态说明、持有属性、持有权利类型、业务来源、登记说明、登记文件、股权性质标签、转股数量、转股价格等字段数据类型，应满足表A.55的要求。

表 A.55 状态信息描述

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明持有状态 | register_asset_holding_status | — | NUMBER | — | 不必填 | 枚举_持有状态持有状态说明 | register_asset_holding_status_description | — | TEXT | — | 不必填 | —持有属性 | register_asset_holding_nature | — | NUMBER | — | 不必填 | 枚举_非公开发行股份类别持有权利类型 | register_asset_equity_type | — | NUMBER | — | 不必填 | 枚举_持有权利类型业务来源 | register_source_type | — | NUMBER | — | 必填 | 枚举_业务来源登记说明 | register_asset_note | — | TEXT | — | 不必填 | —登记文件 | register_asset vérification_doc | — | 文件对象数组 | — | 不必填 | —股权性质标签 | register_equity_type_label | 每个股份类别可以有多个标签 | NUMBER_ARRAY | — | 不必填 | 枚举_股权性质标签转股数量 | register_transfer_equity_number | 业务来源为债转股时填写 | NUMBER | — | 不必填 | —转股价格 | register_transfer_equity_price | 业务来源为债转股时填写 | DECIMAL | — | 不必填 | —

## A.5.3 名册登记

## A.5.3.1 名册基本信息

名册基本信息包括名册主体引用、产品引用、产品名称、产品描述、权利类型、登记日期等字段数据类型，应满足表A.56的要求。

表 A.56 名册基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明名册主体引用 | register_subject_ref | — | CHARACTER | 256 | 不必填 | —产品引用 | register_product_ref | — | CHARACTER | 256 | 不必填 | —产品名称 | register_product_name | — | CHARACTER | 512 | 不必填 | —产品描述 | register_product_description | — | CHARACTER | 1024 | 不必填 | —权利类型 | register_list_asset_type | — | NUMBER | — | 不必填 | 枚举_权利类型登记日期 | register_list_date | — | DATE | 10 | 不必填 | —

## A.5.3.2 股东名册

股东名册包括股东主体引用、股东主体类型、股份性质、认缴金额、实缴金额、持股数量、持股比例等字段数据类型，应满足表A.57的要求。

表 A.57 股东名册

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明股东主体引用 | register_equity_subject_ref | — | CHARACTER | 256 | 不必填 | —股东主体类型 | register_equity_subject_type | — | NUMBER | — | 不必填 | 枚举_主体类型股份性质 | register_equity_type | — | NUMBER | — | 不必填 | 枚举_股份性质认缴金额 | register_equity_capital | — | DECIMAL | — | 不必填 | —实缴金额 | register_equity_capital_paidin | — | DECIMAL | — | 不必填 | —持股数量 | register_equity_number | — | NUMBER | — | 不必填 | —持股比例 | register_equity_shareholding | — | FLOAT | — | 不必填 | —

## A.5.3.3 金融债权人名册

金融债权人应符合《证券期货投资者适当性管理办法》《区域性股权市场监督管理试行办法》及相关监管要求。金融债权人名册包括金融债权人主体引用、金融债权人类型、认购数量、认购金额、金融债权人联系方式等字段数据类型，应满足表A.58的要求。

表 A.58 金融债权人名册

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明金融债权人主体引用 | financial_debt_holder_ref | — | CHARACTER | 256 | 不必填 | —金融债权人类型 | financial_debt_holder_type | — | NUMBER | — | 不必填 | 枚举_主体类型认购数量 | register_debt_holder_subscription_quantity | — | NUMBER | — | 不必填 | —认购金额 | register_debt_holder_subscription_price | — | DECIMAL | — | 不必填 | —金融债权人联系方式 | financial_debt_holder_contact_number | 为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —

## A.5.3.4 基金投资人名册

基金投资人范围应符合《私募投资基金监督管理暂行办法》相关规定。基金投资人名册包括投资人主体引用、投资人主体名称、认购金额、认购数量、基金投资人分类等字段数据类型，应满足表A.59的要求。

表 A.59 基金投资人名册

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明投资人主体引用 | register_in investor_subject_ref | — | CHARACTER | 256 | 不必填 | —投资人主体名称 | register_in investor_name | 为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —认购金额 | register Subscription_amount | — | DECIMAL | — | 不必填 | —认购数量 | register Subscription_number | — | NUMBER | — | 不必填 | —基金投资人分类 | register_fund_investors_classification | 按角色类型 | NUMBER | — | 不必填 | 枚举_基金投资人分类

## A.6 资金结算模型设计

## A.6.1 资金结算基本信息

资金结算基本信息包括结算机构主体引用、结算类型、结算流水号、结算时间、转让产品引用、转让报告引用、结算币种、结算金额、结算说明、结算操作文件、资金结算信息维护时间等字段数据类型，应满足表A.60的要求。

表 A.60 资金结算基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明结算机构主体引用 | settlement_subject_ref | — | CHARACTER | 256 | 不必填 | —结算类型 | settlement_type | — | NUMBER | — | 必填 | 枚举_结算类型结算流水号 | settlement_serial_number | — | CHARACTER | 64 | 不必填 | —结算时间 | settlement_time | — | TIME | 20 | 不必填 | —转让产品引用 | settlement_product_ref | — | CHARACTER | 256 | 不必填 | —转让报告引用 | settlement_transfer_ref | — | CHARACTER | 256 | 不必填 | —结算币种 | settlement_currency | 符合GB/T12406规定 | CHARACTER | 8 | 必填 | 枚举_币种类型结算金额 | settlement_value | — | DECIMAL | 18,6 | 必填 | —结算说明 | settlement_note | — | CHARACTER | 512 | 不必填 | —结算操作文件 | settlement_operation_doc | — | 文件对象数组 | — | 不必填 | —资金结算信息维护时间 | settlement_information_maintenance_time | — | TIME | 20 | 必填 | —

## A.6.2 转出方信息

转出方信息包括转出方银行代号、转出方银行名称、转出方银行账号、转出方账户引用、转出方账户名称、转出方发生前金额、转出方发生后余额等字段数据类型，应满足表A.61的要求。

表 A.61 转出方信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转出方银行代号 | settlement_out_bank_code | — | CHARACTER | 64 | 不必填 | —转出方银行名称 | settlement_out_bank_name | — | CHARACTER | 128 | 不必填 | —转出方银行账号 | settlement_out_bank_account | — | CHARACTER | 512 | 不必填 | —转出方账户引用 | settlement_out_account_object_ref | — | CHARACTER | 256 | 不必填 | —转出方账户名称 | settlement_out_account_name | 转出方为个人时,账户名称做脱敏处理 | CHARACTER | 512 | 不必填 | —转出方发生前金额 | settlement_out_account_balance_before_transfer | — | DECIMAL | 18,6 | 不必填 | —转出方发生后余额 | settlement_out_account_balance_after_transfer | — | DECIMAL | 18,6 | 不必填 | —

## A.6.3 转入方信息

转入方信息包括转入方银行代号、转入方银行名称、转入方银行账号、转入方账户引用、转入方账户名称、转入方发生前金额、转入方发生后余额等字段数据类型，应满足表A.62的要求。

表 A.62 转入方信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明转入方银行代号 | settlement_in_bank_code | — | CHARACTER | 64 | 不必填 | —转入方银行名称 | settlement_in_bank_name | — | CHARACTER | 128 | 不必填 | —转入方银行账号 | settlement_in_bank_account | — | CHARACTER | 512 | 不必填 | —转入方账户引用 | settlement_in_account_object_ref | — | CHARACTER | 256 | 不必填 | —转入方账户名称 | settlement_in_account_name | 转入方为个人时,账户名称做脱敏处理 | CHARACTER | 512 | 不必填 | —转入方发生前金额 | settlement_in_account_balance_before_transfer | — | DECIMAL | 18,6 | 不必填 | —转入方发生后余额 | settlement_in_account_balance_after_transfer | — | DECIMAL | 18,6 | 不必填 | —

## A.7 信披模型设计

## A.7.1 信披基本信息

信披基本信息包括信披对应主体引用、信披对应产品引用、信披类型、提报来源类型、提报来源主体引用、提报来源主体名称、提报时间、提报描述信息等字段数据类型，应满足表A.63的要求。

表 A.63 信披基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明信披对应主体引用 | disclosure_subject_ref | — | CHARACTER | 256 | 必填 | —信披对应产品引用 | disclosure_product_ref | — | CHARACTER | 256 | 不必填 | —信披类型 | disclosure_type | — | NUMBER | — | 必填 | 枚举_信披类型提报来源类型 | disclosure_submit_type | — | NUMBER | — | 必填 | 枚举_提报来源类型提报来源主体引用 | disclosure_referer_subject_ref | — | CHARACTER | 256 | 不必填 | —提报来源主体名称 | disclosure_referer_name | — | CHARACTER | 512 | 不必填 | —提报时间 | disclosure_submit_date | — | DATE | 10 | 必填 | —提报描述信息 | disclosure_submit_description | — | CHARACTER | 512 | 不必填 | —

## A.7.2 企业信息

企业信息包括区域性股权市场主体引用、文件名称、文件、文件简述、代码、内容、开始日期、结束日期等字段数据类型，应满足表A.64的要求。

表 A.64 企业信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明区域性股权市场主体引用 | disclosure_rem_subject_ref | — | CHARACTER | 256 | 必填 | —文件名称 | disclosure_doc_name | — | CHARACTER | 512 | 必填 | —文件 | disclosure_doc | — | 文件对象数组 | — | 不必填 | —文件简述 | disclosure_description | 100字以内文件描述 | CHARACTER | 512 | 必填 | —代码 | disclosure_code | — | CHARACTER | 32 | 不必填 | —内容 | disclosure_content | — | TEXT | — | 必填 | —开始日期 | disclosure_start_date | — | DATE | 10 | 不必填 | —结束日期 | disclosure_end_date | — | DATE | 10 | 不必填 | —

## A.7.3 企业报告信息

企业报告信息包括报告类型、报告名称、报告文件、报告简述、报告发布时间等字段数据类型，应满足表A.65的要求。

表 A.65 企业报告信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明报告类型 | disclosure_enterprise report | — | NUMBER | — | 必填 | 枚举_财报会计期间类型报告名称 | disclosure_enterprise report_name | — | CHARACTER | 512 | 必填 | —报告文件 | disclosure_enterprise report_doc | — | 文件对象数组 | — | 不必填 | —报告简述 | disclosure_enterprise report_description | 100字以内文件描述 | CHARACTER | 512 | 必填 | —报告发布时间 | disclosure_enterprise report_date | — | DATE | 10 | 必填 | —

## A.7.4 公告信息

公告信息包括公告类型、公告名称、公告文件、公告简述、公告时间等字段数据类型，应满足表A.66的要求。

表 A.66 公告信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明公告类型 | disclosure_announcement_type | — | NUMBER | — | 必填 | 枚举_公告类型公告名称 | disclosure_announcement_name | — | CHARACTER | 512 | 必填 | —公告文件 | disclosure_announcement_doc | — | 文件对象数组 | — | 不必填 | —公告简述 | disclosure_announcement_description | 100字以内文件描述 | CHARACTER | 512 | 必填 | —公告时间 | disclosure_announcement_date | — | DATE | 10 | 必填 | —

## A.7.5 重大事件信息

重大事件信息包括重大事件类型、事件名称、事件文件、事件简述、提报时间等字段数据类型，应满足表A.67的要求。

表 A.67 重大事件信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明重大事件类型 | disclosure_majorevent_type | — | NUMBER | — | 必填 | 枚举_重大事件类型事件名称 | disclosure_majorevent_name | — | CHARACTER | 512 | 必填 | —事件文件 | disclosure_majorevent_doc | — | 文件对象数组 | — | 不必填 | —事件简述 | disclosure_majorevent_document_descr | — | CHARACTER | 512 | 必填 | —提报时间 | disclosure_majorevent_reporting_date | — | DATE | 10 | 必填 | —

## A.7.6 诚信档案

## A.7.6.1 事项基本信息

事项基本信息包括认定方主体标识引用、认定方名称、鉴定方主体标识引用、鉴定方名称等字段数据类型，应满足表A.68的要求。

表 A.68 事项基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明认定方主体标识引用 | disclosure_identifier_ref | 非必填,若不在系统中就填写名称 | CHARACTER | 256 | 不必填 | —认定方名称 | disclosure_identifier_name | 认定方为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —鉴定方主体标识引用 | disclosure_auditor_ref | 非必填,若不在系统中就填写名称 | CHARACTER | 256 | 不必填 | —鉴定方名称 | disclosure_auditor_name | 鉴定方为个人时,名称做脱敏处理 | CHARACTER | 512 | 不必填 | —

## A.7.6.2 事项明细信息

事项明细信息包括事项编号、事项名称、事项文件、事项简述、事项类型、效力期限、开始日期、结束日期、状态等字段数据类型，应满足表A.69的要求。

表 A.69 事项明细信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明事项编号 | disclosure_event_id | — | CHARACTER | 64 | 不必填 | —事项名称 | disclosure_event_name | — | CHARACTER | 512 | 必填 | —事项文件 | disclosure_event_doc | — | 文件对象数组 | — | 不必填 | —事项简述 | disclosure_event_description | — | CHARACTER | 512 | 必填 | —事项类型 | disclosure_event_type | — | NUMBER | — | 必填 | 枚举_事项类型效力期限 | disclosure_event_valid_time | — | CHARACTER | 128 | 不必填 | —开始日期 | disclosure_event_start_date | — | DATE | 10 | 不必填 | —结束日期 | disclosure_event_end_date | — | DATE | 10 | 不必填 | —状态 | disclosure_event_status | — | NUMBER | — | 必填 | 枚举_状态

## A.7.7 财务信息

## A.7.7.1 基本财务信息

基本财务信息包括期间起始日期、期间截止日期、报表类型、期末总资产（元）、期末净资产（元）、总负债（元）、本期营业收入（元）、本期利润总额（元）、本期净利润（元）、现金流量（元）、是否有研发费用、研发费用（元）等字段数据类型，应满足表A.70的要求。

表 A.70 基本财务信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明期间起始日期 | disclosure_financial_start_date | — | DATE | 10 | 不必填 | —期间截止日期 | disclosure_financial_end_date | — | DATE | 10 | 不必填 | —报表类型 | disclosure_financial_type | — | NUMBER | — | 必填 | 枚举_报表周期类型期末总资产(元) | disclosure_financial_periodend_total_asset | — | DECIMAL | 18,6 | 不必填 | —期末净资产(元) | disclosure_financial_periodend_net_asset | — | DECIMAL | 18,6 | 不必填 | —总负债(元) | disclosure_financial_periodend_total_liability | — | DECIMAL | 18,6 | 不必填 | —本期营业收入(元) | disclosure_financial_periodend_revenue | — | DECIMAL | 18,6 | 不必填 | —本期利润总额(元) | disclosure_financial_periodend_gross_profit | — | DECIMAL | 18,6 | 不必填 | —本期净利润(元) | disclosure_financial_periodend_net_profit | — | DECIMAL | 18,6 | 不必填 | —现金流量(元) | disclosure_financial_cashflow | — | DECIMAL | 18,6 | 不必填 | —是否有研发费用 | disclosure_financial_whe ther_rd | — | BOOLEAN | — | 不必填 | —研发费用(元) | disclosure_financial_rd_cost | — | DECIMAL | 18,6 | 不必填 | —

## A.7.7.2 财务报表文件

财务报表文件包括资产负债表名称、资产负债表、资产负债表简述、现金流量表名称、现金流量表、现金流量表简述、利润表名称、利润表、利润表简述、财务报表主体引用等字段数据类型，应满足表A.71的要求。

表 A.71 财务报表文件

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明资产负债表名称 | disclosure_financial_balance_sheet_name | — | CHARACTER | 512 | 不必填 | —资产负债表 | disclosure_financial_balance_sheet | — | 文件对象数组 | — | 不必填 | —资产负债表简述 | disclosure_financial_balance_sheet_description | — | CHARACTER | 512 | 不必填 | —现金流量表名称 | disclosure_financial_cashflow_statement_name | — | CHARACTER | 512 | 不必填 | —现金流量表 | disclosure_financial_cashflow_statement | — | 文件对象数组 | — | 不必填 | —现金流量表简述 | disclosure_financial_cashflow_statement_description | — | CHARACTER | 512 | 不必填 | —利润表名称 | disclosure_financial_income_statement_name | — | CHARACTER | 512 | 不必填 | —利润表 | disclosure_financial_income_statement | — | 文件对象数组 | — | 不必填 | —利润表简述 | disclosure_financial_income_statement_description | — | CHARACTER | 512 | 不必填 | —财务报表主体引用 | disclosure_financial_statement_subject_ref | — | CHARACTER | 256 | 不必填 | —

## A.7.8 企业经营信息

## A.7.8.1 经营基本信息

经营基本信息包括业务概述、主营业务情况分析、非主营业务情况分析、资产及负债状况分析、主要股东情况分析、企业重大活动情况、经营报告名称、经营报告文件、经营报告简述、经营信息发布时间等字段数据类型，应满足表A.72的要求。

表 A.72 经营基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明业务概述 | disclosure_business_overview | — | CHARACTER | 2048 | 必填 | —主营业务情况分析 | disclosure_main_business_analysis | — | TEXT | — | 不必填 | —非主营业务情况分析 | disclosure_main_business_analysis_no_n | — | TEXT | — | 不必填 | —资产及负债状况分析 | disclosure_assets_and_liabilities_analysis | — | TEXT | — | 不必填 | —主要股东情况分析 | disclosure_major_shareholders_analysis | — | TEXT | — | 不必填 | —企业重大活动情况 | disclosure_major_events | — | TEXT | — | 不必填 | —经营报告名称 | disclosure_business_report_name | — | CHARACTER | 512 | 必填 | —经营报告文件 | disclosure_business_report_doc | — | 文件对象数组 | — | 不必填 | —经营报告简述 | disclosure_business_report_description | — | CHARACTER | 512 | 必填 | —经营信息发布时间 | disclosure_business_report_date | — | DATE | 10 | 必填 | —

## A.7.8.2 投融资信息

投融资信息包括投资情况分析、募集资金情况分析、重大资产和股权出售情况等字段数据类型，应满足表A.73的要求。

表 A.73 投融资信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明投资情况分析 | disclosure_investment_analysis | — | TEXT | — | 不必填 | —募集资金情况分析 | disclosure_fund_raising_analysis | — | TEXT | — | 不必填 | —重大资产和股权出售情况 | disclosure_sell_situation_analysis | — | TEXT | — | 不必填 | —

## A.7.9 第三方拓展信息

第三方拓展信息包括拓展信息名称、拓展信息文件、拓展信息简述、拓展信息发布时间等字段数据类型，应满足表A.74的要求。

表 A.74 第三方拓展信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明拓展信息名称 | disclosure_expand_name | — | CHARACTER | 512 | 必填 | —拓展信息文件 | disclosure_expand_doc | — | 文件对象数组 | — | 不必填 | —拓展信息简述 | disclosure_expand_description | — | CHARACTER | 512 | 必填 | —拓展信息发布时间 | disclosure_expand_date | — | DATE | 10 | 必填 | —

## A.7.10 历史沿革

## A.7.10.1 历史沿革基本信息

历史沿革基本信息包括历史沿革事件类型、历史沿革事件子类、历史沿革事件名称、历史沿革事件简述、历史沿革事件发生时间、历史沿革事件文件等字段数据类型，应满足表A.75的要求。

表 A.75 历史沿革基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明历史沿革事件类型 | disclosure_historical_evolution_event_type | — | NUMBER | — | 不必填 | 枚举_历史沿革事件类型历史沿革事件子类 | disclosure_historical_evolution_event_subtype | — | NUMBER | — | 不必填 | 枚举_历史沿革事件子类历史沿革事件名称 | disclosure_historical_evolution_event_name | — | CHARACTER | 512 | 不必填 | —历史沿革事件简述 | disclosure_historical_evolution_event_description | — | CHARACTER | 512 | 不必填 | —历史沿革事件发生时间 | disclosure_historical_evolution_event_date | — | DATE | — | 不必填 | —历史沿革事件文件 | disclosure_historical_evolution_event_doc | — | FILE_OBJECT_ARRAY | — | 不必填 | —

## A.7.10.2 上市挂牌信息

上市挂牌信息包括上市挂牌转让所这一个字段数据类型，应满足表A.76的要求。

表 A.76 上市挂牌信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明上市挂牌转让所 | disclosure_t raiding_mark et | — | NUMBER | — | 不必填 | 枚举_市场类型

## A.7.11 中介业务开展情况

中介业务开展情况包括中介业务类型、中介业务开展时间、中介业务文件、中介业务简介、利益冲突防范措施等字段数据类型，应满足表A.77的要求。

表 A.77 中介业务开展情况

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明中介业务类型 | disclosure_intermediary_business_type | — | CHARACTER | 512 | 不必填 | —中介业务开展时间 | disclosure_intermediary_business_date | — | DATE | — | 不必填 | —中介业务文件 | disclosure_intermediary_doc | — | FILE_OBJECT_ARRAY | — | 不必填 | —中介业务简介 | disclosure_intermediary_business_description | — | CHARACTER | 512 | 不必填 | —利益冲突防范措施 | interest_conflict_prevention_measures | — | CHARACTER | 512 | 不必填 | —

## A.7.12 风险处置情况

风险处置情况包括风险名称、风险处置文件、风险处置描述、提报时间等字段数据类型，应满足表A.78的要求。

表 A.78 风险处置情况

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明风险名称 | disclosure_risk_name | — | CHARACTER | 512 | 不必填 | —风险处置文件 | disclosure_risk_disposal_doc | — | FILE_OBJECT_ARRAY | — | 不必填 | —风险处置描述 | disclosure_risk_disposal_description | — | TEXT | — | 不必填 | —提报时间 | disclosure_reporting_time | — | DATE | — | 不必填 | —

## A.8 财务报表模型设计

## A.8.1 财务报表基本信息

财务报表基本信息包括财报主体标识引用、财报主体市场角色、报表所属期起、报表所属期止、财报周期类型、财报格式类型、审计单位、审计单位主体标识引用、审计意见等字段数据类型，应满足表A.79的要求。

表 A.79 财务报表基本信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明财报主体标识引用 | reporter_subject_ref | — | CHARACTER | 256 | 必填 | —财报主体市场角色 | subject_mark et_role | — | NUMBER | — | 必填 | 枚举_市场角色类型报表所属期起 | period_start date | — | DATE | 10 | 必填 | —报表所属期止 | period_end date | — | DATE | 10 | 必填 | —财报周期类型 | period_type | — | NUMBER | — | 必填 | 枚举_报表周期类型财报格式类型 | format_type | — | NUMBER | — | 必填 | 枚举_财报格式类型审计单位 | audit_institution | — | CHARACTER | 256 | 不必填 | —审计单位主体标识引用 | audit_institution_subject_ref | — | CHARACTER | 256 | 不必填 | —审计意见 | audit_opinion | — | CHARACTER | 512 | 不必填 | —

## A.8.2 运营机构财务简况

## A.8.2.1 运营机构利润简况

运营机构利润简况包括营业总收入、主营业务收入、其他业务收入、营业成本、税金及附加、销售费用、管理费用、财务费用、研发费用、投资收益、公允价值变动收益、营业利润、利润总额、所得税、净利润、归属普通股东净利润、少数股东损益等字段数据类型，应满足表A.80的要求。

表 A.80 运营机构利润简况

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明营业总收入 | total_business_revenue | — | DECIMAL | 18,6 | 不必填 | —主营业务收入 | main_business_revenue | — | DECIMAL | 18,6 | 不必填 | —其他业务收入 | other_sales_revenue | — | DECIMAL | 18,6 | 不必填 | —营业成本 | operating_costs | — | DECIMAL | 18,6 | 不必填 | —税金及附加 | tax_and_associated_charge_for_prime_operating | — | DECIMAL | 18,6 | 不必填 | —销售费用 | selling_expenses | — | DECIMAL | 18,6 | 不必填 | —管理费用 | administrative_expenses | — | DECIMAL | 18,6 | 不必填 | —财务费用 | financial_expense | — | DECIMAL | 18,6 | 不必填 | —研发费用 | research_and_development_expenses | — | DECIMAL | 18,6 | 不必填 | —投资收益 | investment_income | — | DECIMAL | 18,6 | 不必填 | —公允价值变动收益 | gain_on_fair_value_chang e | — | DECIMAL | 18,6 | 不必填 | —营业利润 | operating_profit | — | DECIMAL | 18,6 | 不必填 | —利润总额 | total_profit | — | DECIMAL | 18,6 | 不必填 | —所得税 | income_tax | — | DECIMAL | 18,6 | 不必填 | —净利润 | NP | — | DECIMAL | 18,6 | 不必填 | —归属普通股东净利润 | NP_common_equity | — | DECIMAL | 18,6 | 不必填 | —少数股东损益 | minority_interest_income | — | DECIMAL | 18,6 | 不必填 | —

## A.8.2.2 运营机构资产负债简况

运营机构资产负债简况包括货币资金、转让性金融资产、衍生金融工具（资产）、应收账款及应收票据、其他应收款、存货、其他流动资产、流动资产合计、债权投资、其他债权投资、长期股权投资、其他权益工具投资、其他非流动金融资产、投资性房地产、固定资产总值、累计折旧及减值、固定资产净值、在建工程、使用权资产、无形资产、开发支出、商誉、非流动资产合计、总资产、短期借款、转让性金融负债、衍生金融工具（负债）、应付账款及应付票据、应交税费、其他流动负债、流动负债合计、长期借款、应付债券、其他非流动负债、非流动负债合计、总负债、股本、其他权益工具、资本公积、留存收益、其他综合收益、归属母公司股东权益、少数股东权益、股东权益合计、总负债及股东权益等字段数据类型，应满足表A.81的要求。

表 A.81 运营机构资产负债简况

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明货币资金 | cash | — | DECIMAL | 18,6 | 不必填 | —转让性金融资产 | trading_financial_assets | — | DECIMAL | 18,6 | 不必填 | —衍生金融工具(资产) | financial_de rivatives_assets | — | DECIMAL | 18,6 | 不必填 | —应收账款及应收票据 | AR_and_NR | — | DECIMAL | 18,6 | 不必填 | —其他应收款 | other_receivables | — | DECIMAL | 18,6 | 不必填 | —存货 | inventories | — | DECIMAL | 18,6 | 不必填 | —其他流动资产 | other_CA | — | DECIMAL | 18,6 | 不必填 | —流动资产合计 | total_CA | — | DECIMAL | 18,6 | 不必填 | —债权投资 | debt_investments | — | DECIMAL | 18,6 | 不必填 | —其他债权投资 | other_debt_investments | — | DECIMAL | 18,6 | 不必填 | —长期股权投资 | LT_equity_investment | — | DECIMAL | 18,6 | 不必填 | —其他权益工具投资 | other_equity_instrument | — | DECIMAL | 18,6 | 不必填 | —其他非流动金融资产 | other_non_current_financial_assets | — | DECIMAL | 18,6 | 不必填 | —投资性房地产 | real_estate_investment | — | DECIMAL | 18,6 | 不必填 | —固定资产总值 | total_FA | — | DECIMAL | 18,6 | 不必填 | —累计折旧及减值 | accumulated_depreciation_and_decrease | — | DECIMAL | 18,6 | 不必填 | —固定资产净值 | net_worth_FA | — | DECIMAL | 18,6 | 不必填 | —在建工程 | CIP | — | DECIMAL | 18,6 | 不必填 | —使用权资产 | right_of_use_assets | — | DECIMAL | 18,6 | 不必填 | —无形资产 | IA | — | DECIMAL | 18,6 | 不必填 | —开发支出 | development_costs | — | DECIMAL | 18,6 | 不必填 | —商誉 | goodwill | — | DECIMAL | 18,6 | 不必填 | —非流动资产合计 | total_NCA | — | DECIMAL | 18,6 | 不必填 | —总资产 | total_assets | — | DECIMAL | 18,6 | 不必填 | —短期借款 | ST_borrowing | — | DECIMAL | 18,6 | 不必填 | —转让性金融负债 | trading_financial_liabilities | — | DECIMAL | 18,6 | 不必填 | —衍生金融工具(负债) | financial_de rivatives_liabilities | — | DECIMAL | 18,6 | 不必填 | —应付账款及应付票据 | AP_and_NP | — | DECIMAL | 18,6 | 不必填 | —应交税费 | tax_payable | — | DECIMAL | 18,6 | 不必填 | —其他流动负债 | other_CL | — | DECIMAL | 18,6 | 不必填 | —流动负债合计 | total_CL | — | DECIMAL | 18,6 | 不必填 | —长期借款 | LT_loans | — | DECIMAL | 18,6 | 不必填 | —应付债券 | bond_payable | — | DECIMAL | 18,6 | 不必填 | —其他非流动负债 | other_NCL | — | DECIMAL | 18,6 | 不必填 | —非流动负债合计 | total_NCL | — | DECIMAL | 18,6 | 不必填 | —总负债 | total_liabilities | — | DECIMAL | 18,6 | 不必填 | —股本 | number_of_common_equity | — | DECIMAL | 18,6 | 不必填 | —其他权益工具 | other_equity_instruments | — | DECIMAL | 18,6 | 不必填 | —资本公积 | equity_investment_premium | — | DECIMAL | 18,6 | 不必填 | —留存收益 | retained_earnings | — | DECIMAL | 18,6 | 不必填 | —其他综合收益 | OCI | — | DECIMAL | 18,6 | 不必填 | —归属母公司股东权益 | parent_company_equity | — | DECIMAL | 18,6 | 不必填 | —少数股东权益 | minority_profit | — | DECIMAL | 18,6 | 不必填 | —股东权益合计 | option_rights | — | DECIMAL | 18,6 | 不必填 | —总负债及股东权益 | total_liabilities_and_total_equity | — | DECIMAL | 18,6 | 不必填 | —

## A.8.2.3 运营机构现金流简况

运营机构现金流简况包括销售商品、提供劳务收到的现金、购买商品、接受劳务支付的现金、经营活动产生的现金流量净额、收回投资收到的现金、取得投资收益收到的现金、处置固定资产、无形资产和其他长期资产收回的现金净额、购建固定资产、无形资产和其他长期资产支付的现金、投资支付的现金、投资活动产生的现金流量净额、吸收投资收到的现金、取得借款收到的现金、非公开发行债券收到的现金、偿还债务支付的现金、分配股利、利润或偿付利息支付的现金、筹资活动产生的现金流量净额等字段数据类型，应满足表A.82的要求。

表 A.82 运营机构现金流简况

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明销售商品、提供劳务收到的现金 | cash_received_from_sales_of_goods_or_rendering_services | — | DECIMAL | 18,6 | 不必填 | —购买商品、接受劳务支付的现金 | cash_paid_for_commodities_and_services | — | DECIMAL | 18,6 | 不必填 | —经营活动产生的现金流量净额 | net_CFO | — | DECIMAL | 18,6 | 不必填 | —收回投资收到的现金 | cash_receipts_from_investments_withdrawa | — | DECIMAL | 18,6 | 不必填 | —取得投资收益收到的现金 | cash_receipts_from_return_on_investments | — | DECIMAL | 18,6 | 不必填 | —处置固定资产、无形资产和其他长期资产收回的现金净额 | net_cash_disposal_FA_IA_LTA | — | DECIMAL | 18,6 | 不必填 | —购建固定资产、无形资产和其他长期资产支付的现金 | cash_purchase_FA_IA_LTA | — | DECIMAL | 18,6 | 不必填 | —投资支付的现金 | cash_payment_for_investment | — | DECIMAL | 18,6 | 不必填 | —投资活动产生的现金流量净额 | net_investing_cashflow | — | DECIMAL | 18,6 | 不必填 | —吸收投资收到的现金 | cash_received_for_attracted_investment | — | DECIMAL | 18,6 | 不必填 | —取得借款收到的现金 | cash_raised_from_loans | — | DECIMAL | 18,6 | 不必填 | —非公开发行债券收到的现金 | cash_proceeds_of_bond_issue | — | DECIMAL | 18,6 | 不必填 | —偿还债务支付的现金 | cash_debt_repayment | — | DECIMAL | 18,6 | 不必填 | —分配股利、利润或偿付利息支付的现金 | cash_distribution_of_dividend_profit_or_interest_payment | — | DECIMAL | 18,6 | 不必填 | —筹资活动产生的现金流量净额 | net_financing_cash_flow | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3 企业合并财务报表

## A.8.3.1 企业报表调整说明

企业报表调整说明包括显示币种、原始币种、转换汇率、汇率类型、税率、税率说明、调整原因、调整说明、公告日期、数据来源等字段数据类型，应满足表A.83的要求。

表 A.83 企业报表调整说明

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明显示币种 | display_currency | — | CHARACTER | 16 | 不必填 | 枚举_币种类型原始币种 | original_currency | — | CHARACTER | 16 | 不必填 | 枚举_币种类型转换汇率 | exchange_rate | — | DECIMAL | 18,6 | 不必填 | —汇率类型 | exchange_rate_type | — | NUMBER | — | 不必填 | 枚举_汇率类型税率 | tax_rate | — | DECIMAL | 9,6 | 不必填 | —税率说明 | tax_rate_explanation | — | CHARACTER | 512 | 不必填 | —调整原因 | adjustment_reason | — | CHARACTER | 512 | 不必填 | —调整说明 | adjustment_explanation | — | CHARACTER | 512 | 不必填 | —公告日期 | announcement_date | — | DATE | — | 不必填 | —数据来源 | data_source | — | CHARACTER | 512 | 不必填 | —

## A.8.3.2 企业合并资产负债表

## A.8.3.2.1 流动资产

流动资产包括货币资金、转让性金融资产、衍生金融资产、应收票据及应收账款、应收票据、应收账款、应收款项融资、预付款项、其他应收款（合计）、应收股利、应收利息、其他应收款、买入返售金融资产、存货、消耗性生物资产、合同资产、划分为持有待售的资产、一年内到期的非流动资产、待摊费用、其他流动资产、其他金融类流动资产、流动资产差额（特殊报表科目）、流动资产差额（合计平衡项目）、流动资产合计等字段数据类型，应满足表A.84的要求。

表 A.84 流动资产

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明货币资金 | monetary_capital | — | DECIMAL | 18,6 | 不必填 | —转让性金融资产 | trading_financial_assets | — | DECIMAL | 18,6 | 不必填 | —衍生金融资产 | financial_de rivative_assets | — | DECIMAL | 18,6 | 不必填 | —应收票据及应收账款 | NR_and_AR | — | DECIMAL | 18,6 | 不必填 | —应收票据 | NR | — | DECIMAL | 18,6 | 不必填 | —应收账款 | AR | — | DECIMAL | 18,6 | 不必填 | —应收款项融资 | accounts_receivable_financing | — | DECIMAL | 18,6 | 不必填 | —预付款项 | prepayment | — | DECIMAL | 18,6 | 不必填 | —其他应收款(合计) | total_other_ receivables | — | DECIMAL | 18,6 | 不必填 | —应收股利 | dividend_receivable | — | DECIMAL | 18,6 | 不必填 | —应收利息 | interest_receivable | — | DECIMAL | 18,6 | 不必填 | —其他应收款 | other_receivables | — | DECIMAL | 18,6 | 不必填 | —买入返售金融资产 | purchase_of_repurchasing_financial_assets | — | DECIMAL | 18,6 | 不必填 | —存货 | inventories | — | DECIMAL | 18,6 | 不必填 | —消耗性生物资产 | including_consumable_biological_assets | — | DECIMAL | 18,6 | 不必填 | —合同资产 | contract_assets | — | DECIMAL | 18,6 | 不必填 | —划分为持有待售的资产 | disposable_assets_holding | — | DECIMAL | 18,6 | 不必填 | —一年内到期的非流动资产 | NCA_within_one_year | — | DECIMAL | 18,6 | 不必填 | —待摊费用 | unamortized_expenditures | — | DECIMAL | 18,6 | 不必填 | —其他流动资产 | other_CA | — | DECIMAL | 18,6 | 不必填 | —其他金融类流动资产 | other_financial_CA | — | DECIMAL | 18,6 | 不必填 | —流动资产差额(特殊报表科目) | diff_CA_special_items | — | DECIMAL | 18,6 | 不必填 | —流动资产差额(合计平衡项目) | diff_CA_balance_items | — | DECIMAL | 18,6 | 不必填 | —流动资产合计 | total_CA | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.2.2 非流动资产

非流动资产包括发放贷款及垫款、以公允价值且其变动计入其他综合收益的金融资产、以摊余成本计量的金融资产、债权投资、其他债权投资、可供出售金融资产、其他权益工具投资、持有至到期投资、其他非流动金融资产、长期应收款、长期股权投资、投资性房地产、固定资产（合计）、固定资产、固定资产清理、在建工程（合计）、在建工程、工程物资、生产性生物资产、油气资产、使用权资产、无形资产、开发支出、商誉、长期待摊费用、递延所得税资产、其他非流动资产、非流动资产差额（特殊报表科目）、非流动资产差额（合计平衡项目）、非流动资产合计、资产差额（特殊报表科目）、资产差额（合计平衡项目）、资产总计等字段数据类型，应满足表A.85的要求。

表 A.85 非流动资产

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明发放贷款及垫款 | issued_loan_and_advance | — | DECIMAL | 18,6 | 不必填 | —以公允价值且其变动计入其他综合收益的金融资产 | FVOCI | — | DECIMAL | 18,6 | 不必填 | —以摊余成本计量的金融资产 | AMC | — | DECIMAL | 18,6 | 不必填 | —债权投资 | debt_investments | — | DECIMAL | 18,6 | 不必填 | —其他债权投资 | other_debt_investments | — | DECIMAL | 18,6 | 不必填 | —可供出售金融资产 | AFS | — | DECIMAL | 18,6 | 不必填 | —其他权益工具投资 | other_equity_instrument | — | DECIMAL | 18,6 | 不必填 | —持有至到期投资 | HTM | — | DECIMAL | 18,6 | 不必填 | —其他非流动金融资产 | other_non_current_financial_assets | — | DECIMAL | 18,6 | 不必填 | —长期应收款 | LT_receivables | — | DECIMAL | 18,6 | 不必填 | —长期股权投资 | LT_equity_investment | — | DECIMAL | 18,6 | 不必填 | —投资性房地产 | real_estate_investment | — | DECIMAL | 18,6 | 不必填 | —固定资产(合计) | total_FA | — | DECIMAL | 18,6 | 不必填 | —固定资产 | FA | — | DECIMAL | 18,6 | 不必填 | —固定资产清理 | disposal_FA | — | DECIMAL | 18,6 | 不必填 | —在建工程(合计) | total_CIP | — | DECIMAL | 18,6 | 不必填 | —在建工程 | construction_in_process | — | DECIMAL | 18,6 | 不必填 | —工程物资 | engineering_materials | — | DECIMAL | 18,6 | 不必填 | —生产性生物资产 | regenerating_biological_assets | — | DECIMAL | 18,6 | 不必填 | —油气资产 | oil_and_gas_reserves | — | DECIMAL | 18,6 | 不必填 | —使用权资产 | right_of_use_assets | — | DECIMAL | 18,6 | 不必填 | —无形资产 | IA | — | DECIMAL | 18,6 | 不必填 | —开发支出 | development_costs | — | DECIMAL | 18,6 | 不必填 | —商誉 | goodwill | — | DECIMAL | 18,6 | 不必填 | —长期待摊费用 | LT_unamortized_expenditures | — | DECIMAL | 18,6 | 不必填 | —递延所得税资产 | deferred_income_tax_asset | — | DECIMAL | 18,6 | 不必填 | —其他非流动资产 | other_NCA | — | DECIMAL | 18,6 | 不必填 | —非流动资产差额(特殊报表科目) | diff_NCA_special_items | — | DECIMAL | 18,6 | 不必填 | —非流动资产差额(合计平衡项目) | diff_NCA_balance_items | — | DECIMAL | 18,6 | 不必填 | —非流动资产合计 | total_NCA | — | DECIMAL | 18,6 | 不必填 | —资产差额(特殊报表科目) | diff_total_assets_special_items | — | DECIMAL | 18,6 | 不必填 | —资产差额(合计平衡项目) | diff_total_assets_balance_items | — | DECIMAL | 18,6 | 不必填 | —资产总计 | total_assets | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.2.3 流动负债

流动负债包括短期借款、转让性金融负债、衍生金融负债、应付票据及应付账款、应付票据、应付账款、预收款项、合同负债、应付手续费及佣金、应付职工薪酬、应交税费、其他应付款（合计）、应付利息、应付股利、其他应付款、划分为持有待售的负债、一年内到期的非流动负债、预提费用、递延收益-流动负债、应付短期债券、其他流动负债、其他金融类流动负债、流动负债差额（特殊报表科目）、流动负债差额（合计平衡项目）、流动负债合计等字段数据类型，应满足表A.86的要求。

表A.86 流动负债

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明短期借款 | ST_borrowing | — | DECIMAL | 18,6 | 不必填 | —转让性金融负债 | trading_financial_liabilities | — | DECIMAL | 18,6 | 不必填 | —衍生金融负债 | financial_de rivative_liabilities | — | DECIMAL | 18,6 | 不必填 | —应付票据及应付账款 | AP_and_NP | — | DECIMAL | 18,6 | 不必填 | —应付票据 | NP | — | DECIMAL | 18,6 | 不必填 | —应付账款 | AP | — | DECIMAL | 18,6 | 不必填 | —预收款项 | unearned_revenue | — | DECIMAL | 18,6 | 不必填 | —合同负债 | liabilities_of_contracts | — | DECIMAL | 18,6 | 不必填 | —应付手续费及佣金 | fees_and_commission_payable | — | DECIMAL | 18,6 | 不必填 | —应付职工薪酬 | salaries_payable | — | DECIMAL | 18,6 | 不必填 | —应交税费 | various_tax_payables | — | DECIMAL | 18,6 | 不必填 | —其他应付款(合计) | total_other_payable | — | DECIMAL | 18,6 | 不必填 | —应付利息 | interest_payable | — | DECIMAL | 18,6 | 不必填 | —应付股利 | dividend_payable | — | DECIMAL | 18,6 | 不必填 | —其他应付款 | other_payables | — | DECIMAL | 18,6 | 不必填 | —划分为持有待售的负债 | classified_a_s_liabilities_held_for_sale | — | DECIMAL | 18,6 | 不必填 | —一年内到期的非流动负债 | NCL_within_one_year | — | DECIMAL | 18,6 | 不必填 | —预提费用 | accrued_expenditures | — | DECIMAL | 18,6 | 不必填 | —递延收益-流动负债 | deferred_income_CL | — | DECIMAL | 18,6 | 不必填 | —应付短期债券 | SL_bond_payable | — | DECIMAL | 18,6 | 不必填 | —其他流动负债 | other_CL | — | DECIMAL | 18,6 | 不必填 | —其他金融类流动负债 | other_financial_CL | — | DECIMAL | 18,6 | 不必填 | —流动负债差额(特殊报表科目) | diff_CL_special_items | — | DECIMAL | 18,6 | 不必填 | —流动负债差额(合计平衡项目) | diff_CL_balance_items | — | DECIMAL | 18,6 | 不必填 | —流动负债合计 | total_CL | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.2.4 非流动负债

非流动负债包括长期借款、应付债券、租赁负债、长期应付款（合计）、长期应付款、专项应付款、长期应付职工薪酬、预计负债、递延所得税负债、递延收益-非流动负债、其他非流动负债、非流动负债差额（特殊报表科目）、非流动负债差额（合计平衡项目）、非流动负债合计、负债差额（特殊报表科目）、负债差额（合计平衡项目）、负债合计等字段数据类型，应满足表A.87的要求。

表 A.87 非流动负债

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明长期借款 | LT_borrowing | — | DECIMAL | 18,6 | 不必填 | —应付债券 | bond_payable_liabilities | — | DECIMAL | 18,6 | 不必填 | —租赁负债 | lease_liabilities | — | DECIMAL | 18,6 | 不必填 | —长期应付款(合计) | total_LT_payables | — | DECIMAL | 18,6 | 不必填 | —长期应付款 | LT_payable | — | DECIMAL | 18,6 | 不必填 | —专项应付款 | specific_item_payable | — | DECIMAL | 18,6 | 不必填 | —长期应付职工薪酬 | LT_salaries_payable | — | DECIMAL | 18,6 | 不必填 | —预计负债 | accrued_liabilities | — | DECIMAL | 18,6 | 不必填 | —递延所得税负债 | deferred_income_tax_liabilities | — | DECIMAL | 18,6 | 不必填 | —递延收益-非流动负债 | deferred_income_NCL | — | DECIMAL | 18,6 | 不必填 | —其他非流动负债 | other_NCL | — | DECIMAL | 18,6 | 不必填 | —非流动负债差额(特殊报表科目) | diff_NCL_special_items | — | DECIMAL | 18,6 | 不必填 | —非流动负债差额(合计平衡项目) | diff_NCL_balance_items | — | DECIMAL | 18,6 | 不必填 | —非流动负债合计 | total_NCL | — | DECIMAL | 18,6 | 不必填 | —负债差额(特殊报表科目) | diff_liabilities_special_items | — | DECIMAL | 18,6 | 不必填 | —负债差额(合计平衡项目) | diff_liabilities_balance_items | — | DECIMAL | 18,6 | 不必填 | —负债合计 | total_liabilities | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.2.5 所有者权益（或股东权益）

所有者权益（或股东权益）包括实收资本（或股本）、其他权益工具、优先股、永续债、资本公积金、（减）库存股、其他综合收益、专项储备、盈余公积金、一般风险准备、未分配利润、外币报表折算差额、未确认的投资损失、股东权益差额（特殊报表科目）、股东权益差额（合计平衡项目）、归属于母公司所有者权益合计、少数股东权益、所有者权益合计、负债及股东权益差额（特殊报表项目）、负债及股东权益差额（合计平衡项目）、负债和所有者权益总计等字段数据类型，应满足表A.88的要求。

表 A.88 所有者权益（或股东权益）

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明实收资本(或股本) | paid_in_capital | — | DECIMAL | 18,6 | 不必填 | —其他权益工具 | other_equity_instruments | — | DECIMAL | 18,6 | 不必填 | —优先股 | including_preference_shares | — | DECIMAL | 18,6 | 不必填 | —永续债 | including_perpetual_debt | — | DECIMAL | 18,6 | 不必填 | —资本公积金 | capital_reserve | — | DECIMAL | 18,6 | 不必填 | —(减)库存股 | less_treasury_stock | — | DECIMAL | 18,6 | 不必填 | —其他综合收益 | OCI | — | DECIMAL | 18,6 | 不必填 | —专项储备 | specific_reserve | — | DECIMAL | 18,6 | 不必填 | —盈余公积金 | surplus_reserve | — | DECIMAL | 18,6 | 不必填 | —一般风险准备 | generic_risk_reserve | — | DECIMAL | 18,6 | 不必填 | —未分配利润 | undistributed_profit | — | DECIMAL | 18,6 | 不必填 | —外币报表折算差额 | converted_difference_on_foreign_currency_statements | — | DECIMAL | 18,6 | 不必填 | —未确认的投资损失 | unidentified_investment_loss | — | DECIMAL | 18,6 | 不必填 | —股东权益差额(特殊报表科目) | diff_shareholders_equity_special_items | — | DECIMAL | 18,6 | 不必填 | —股东权益差额(合计平衡项目) | diff_shareholders_equity_balance_items | — | DECIMAL | 18,6 | 不必填 | —归属于母公司所有者权益合计 | parent_company_equity | — | DECIMAL | 18,6 | 不必填 | —少数股东权益 | minority_profit | — | DECIMAL | 18,6 | 不必填 | —所有者权益合计 | total_owners_equity | — | DECIMAL | 18,6 | 不必填 | —负债及股东权益差额(特殊报表项目) | diff_liabilities_and_owners_equity_special_items | — | DECIMAL | 18,6 | 不必填 | —负债及股东权益差额(合计平衡项目) | diff_liabilities_and_owners_equity_balance_items | — | DECIMAL | 18,6 | 不必填 | —负债和所有者权益总计 | total_liabilities_and_owners_equity | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.3 企业合并利润表

企业合并利润表包括营业总收入、营业收入、营业总成本、营业成本、产品、地区、税金及附加、销售费用、管理费用、研发费用、财务费用、利息费用、（减）利息收入、（加）其他收益、投资净收益、对联营企业和合营企业的投资收益、以摊余成本计量的金融资产终止确认收益、净敞口套期收益、公允价值变动净收益、资产减值损失、信用减值损失、资产处置收益、汇兑净收益、（加）营业利润差额（特殊报表科目）、营业利润差额（合计平衡项目）、营业利润、（加）营业外收入、（减）营业外支出、非流动资产处置净损失、（加）利润总额差额（特殊报表科目）、利润总额差额（合计平衡项目）、利润总额、（减）所得税、（加）未确认的投资损失、（加）净利润差额（特殊报表科目）、净利润差额（合计平衡项目）、净利润、持续经营净利润、终止经营净利润、（减）少数股东损益、归属于母公司所有者的净利润、（加）其他综合收益、综合收益总额、（减）归属于少数股东综合收益总额、归属于母公司普通股东综合收益总额、每股收益、基本每股收益、稀释每股收益等字段数据类型，应满足表A.89的要求。

表 A.89 企业合并利润表

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明营业总收入 | total_operating_income | — | DECIMAL | 18,6 | 不必填 | —营业收入 | operating_revenue | — | DECIMAL | 18,6 | 不必填 | —营业总成本 | total_operating_costs | — | DECIMAL | 18,6 | 不必填 | —营业成本 | operating_costs | — | DECIMAL | 18,6 | 不必填 | —产品 | product | — | DECIMAL | 18,6 | 不必填 | —地区 | area | — | DECIMAL | 18,6 | 不必填 | —税金及附加 | tax_and_associated_charge_for_prime_operating | — | DECIMAL | 18,6 | 不必填 | —销售费用 | selling_expenses | — | DECIMAL | 18,6 | 不必填 | —管理费用 | administrative_expenses | — | DECIMAL | 18,6 | 不必填 | —研发费用 | research_and_development_expenses | — | DECIMAL | 18,6 | 不必填 | —财务费用 | financial_expense | — | DECIMAL | 18,6 | 不必填 | —利息费用 | including_interest_expense | — | DECIMAL | 18,6 | 不必填 | —(减)利息收入 | less_interest_income | — | DECIMAL | 18,6 | 不必填 | —(加)其他收益 | add_other_investment_income | — | DECIMAL | 18,6 | 不必填 | —投资净收益 | net_investment_income | — | DECIMAL | 18,6 | 不必填 | —对联营企业和合营企业的投资收益 | incl_income_from_investment_to_joint_ventures | — | DECIMAL | 18,6 | 不必填 | —以摊余成本计量的金融资产终止确认收益 | gains_from_the_derecognition_AMC | — | DECIMAL | 18,6 | 不必填 | —净敞口套期收益 | net_exposure_hedging_gains_and_losses | — | DECIMAL | 18,6 | 不必填 | —公允价值变动净收益 | FVGL | — | DECIMAL | 18,6 | 不必填 | —资产减值损失 | impairment_losses_on_assets | — | DECIMAL | 18,6 | 不必填 | —信用减值损失 | impairment_losses_on_goodwill | — | DECIMAL | 18,6 | 不必填 | —资产处置收益 | gain_on_disposal_of_assets | — | DECIMAL | 18,6 | 不必填 | —汇兑净收益 | exchang_net_income | — | DECIMAL | 18,6 | 不必填 | —(加)营业利润差额(特殊报表科目) | diff_operating_profit_special_items | — | DECIMAL | 18,6 | 不必填 | —营业利润差额(合计平衡项目) | diff_operating_profit_balance_items | — | DECIMAL | 18,6 | 不必填 | —营业利润 | operating_profit | — | DECIMAL | 18,6 | 不必填 | —(加)营业外收入 | add_non-operating_revenue | — | DECIMAL | 18,6 | 不必填 | —(减)营业外支出 | less_non-operating_expenses | — | DECIMAL | 18,6 | 不必填 | —非流动资产处置净损失 | including_net_losses_on_disposal_NCA | — | DECIMAL | 18,6 | 不必填 | —(加)利润总额差额(特殊报表科目) | diff_total_profit_special_items | — | DECIMAL | 18,6 | 不必填 | —利润总额差额(合计平衡项目) | diff_total_profit_balance_items | — | DECIMAL | 18,6 | 不必填 | —利润总额 | total_profit | — | DECIMAL | 18,6 | 不必填 | —(减)所得税 | less_income_tax | — | DECIMAL | 18,6 | 不必填 | —(加)未确认的投资损失 | add_unidentified_investment_loss | — | DECIMAL | 18,6 | 不必填 | —(加)净利润差额(特殊报表科目) | diff_NP_special_items | — | DECIMAL | 18,6 | 不必填 | —净利润差额(合计平衡项目) | diff_NP_balance_items | — | DECIMAL | 18,6 | 不必填 | —净利润 | NP | — | DECIMAL | 18,6 | 不必填 | —持续经营净利润 | NP_continuing_operations | — | DECIMAL | 18,6 | 不必填 | —终止经营净利润 | NP_discontinued_operations | — | DECIMAL | 18,6 | 不必填 | —(减)少数股东损益 | minority_interest_income | — | DECIMAL | 18,6 | 不必填 | —归属于母公司所有者的净利润 | NP_parent_company | — | DECIMAL | 18,6 | 不必填 | —(加)其他综合收益 | OCI | — | DECIMAL | 18,6 | 不必填 | —综合收益总额 | TCI | — | DECIMAL | 18,6 | 不必填 | —(减)归属于少数股东综合收益总额 | TCI_minority_shareholders | — | DECIMAL | 18,6 | 不必填 | —归属于母公司普通股东综合收益总额 | TCI_common_shareholders | — | DECIMAL | 18,6 | 不必填 | —每股收益 | EPS | — | DECIMAL | 18,6 | 不必填 | —基本每股收益 | BEPS | — | DECIMAL | 18,6 | 不必填 | —稀释每股收益 | DEPS | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.4 企业合并现金流量表

## A.8.3.4.1 经营活动产生的现金流量

经营活动产生的现金流量包括销售商品、提供劳务收到的现金、收到的税费返还、收到其他与经营活动有关的现金、经营活动现金流入（金融类）、经营活动现金流入差额（特殊报表科目）、经营活动现金流入差额（合计平衡项目）、经营活动现金流入小计、购买商品、接受劳务支付的现金、支付给职工以及为职工支付的现金、支付的各项税费、支付其他与经营活动有关的现金、经营活动现金流出（金融类）、经营活动现金流出差额（特殊报表科目）、经营活动现金流出差额（合计平衡项目）、经营活动现金流出小计、经营活动产生的现金流量净额差额（合计平衡项目）、经营活动产生的现金流量净额等字段数据类型，应满足表A.90的要求。

表 A.90 经营活动产生的现金流量

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明销售商品、提供劳务收到的现金 | cash_received_from_sales_of_goods_or_rendering_services | — | DECIMAL | 18,6 | 不必填 | —收到的税费返还 | refunds_of_taxes_and_levies | — | DECIMAL | 18,6 | 不必填 | —收到其他与经营活动有关的现金 | other_CFO_received | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流入(金融类) | CFO_in | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流入差额(特殊报表科目) | diff_CFO_in_special_items | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流入差额(合计平衡项目) | diff_CFO_in_balance_items | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流入小计 | total_CFO_in | — | DECIMAL | 18,6 | 不必填 | —购买商品、接受劳务支付的现金 | cash_paid_for_commodities_and_services | — | DECIMAL | 18,6 | 不必填 | —支付给职工以及为职工支付的现金 | cash_paid_behalf_of_employees | — | DECIMAL | 18,6 | 不必填 | —支付的各项税费 | various_tax es_paid | — | DECIMAL | 18,6 | 不必填 | —支付其他与经营活动有关的现金 | other_CFO_p aid | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流出(金融类) | CFO_out | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流出差额(特殊报表科目) | diff_CFO_out_special_items | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流出差额(合计平衡项目) | diff_CFO_out_balance_items | — | DECIMAL | 18,6 | 不必填 | —经营活动现金流出小计 | total_CFO_out | — | DECIMAL | 18,6 | 不必填 | —经营活动产生的现金流量净额差额(合计平衡项目) | diff_CFO_balance_items | — | DECIMAL | 18,6 | 不必填 | —经营活动产生的现金流量净额 | CFO | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.4.2 投资活动产生的现金流量

投资活动产生的现金流量包括收回投资收到的现金、取得投资收益收到的现金、处置固定资产、无形资产和其他长期资产收回的现金净额、处置子公司及其他营业单位收到的现金净额、收到其他与投资活动有关的现金、投资活动现金流入差额（特殊报表科目）、投资活动现金流入差额（合计平衡项目）、投资活动现金流入小计、购建固定资产、无形资产和其他长期资产支付的现金、投资支付的现金、取得子公司及其他营业单位支付的现金净额、支付其他与投资活动有关的现金、投资活动现金流出差额（特殊报表科目）、投资活动现金流出差额（合计平衡项目）、投资活动现金流出小计、投资活动产生的现金流量净额差额（合计平衡项目）、投资活动产生的现金流量净额等字段数据类型，应满足表A.91的要求。

表 A.91 投资活动产生的现金流量

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明收回投资收到的现金 | cash_receipts_from_investments_withdrawal | — | DECIMAL | 18,6 | 不必填 | —取得投资收益收到的现金 | cash_receipts_from_return_on_investments | — | DECIMAL | 18,6 | 不必填 | —处置固定资产、无形资产和其他长期资产收回的现金净额 | net_cash_disposal_FA_IA_LTA | — | DECIMAL | 18,6 | 不必填 | —处置子公司及其他营业单位收到的现金净额 | net_cash_disposal_of_subsidiary_or_other_business_unit | — | DECIMAL | 18,6 | 不必填 | —收到其他与投资活动有关的现金 | other_CFI | — | DECIMAL | 18,6 | 不必填 | —投资活动现金流入差额(特殊报表科目) | diff_CFI_in_special_items | — | DECIMAL | 18,6 | 不必填 | —投资活动现金流入差额(合计平衡项目) | diff_CFI_in_balance_items | — | DECIMAL | 18,6 | 不必填 | —投资活动现金流入小计 | total_CFI | — | DECIMAL | 18,6 | 不必填 | —购建固定资产、无形资产和其他长期资产支付的现金 | cash_purchase_FA_IA_LTA | — | DECIMAL | 18,6 | 不必填 | —投资支付的现金 | cash_payment_for_investment | — | DECIMAL | 18,6 | 不必填 | —取得子公司及其他营业单位支付的现金净额 | net_cash_purchase_of_subsidiaries_and_other_associated_entities | — | DECIMAL | 18,6 | 不必填 | —支付其他与投资活动有关的现金 | other_investing_cash_outflow | — | DECIMAL | 18,6 | 不必填 | —投资活动现金流出差额(特殊报表科目) | diff_CFI_out_special_items | — | DECIMAL | 18,6 | 不必填 | —投资活动现金流出差额(合计平衡项目) | diff_CFI_out_balance_itemsdiff_CFI_out_balance_items | — | DECIMAL | 18,6 | 不必填 | —投资活动现金流出小计 | total_CFI_out | — | DECIMAL | 18,6 | 不必填 | —投资活动产生的现金流量净额差额(合计平衡项目) | diff_CFI_balance_items | — | DECIMAL | 18,6 | 不必填 | —投资活动产生的现金流量净额 | CFI | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.4.3 筹资活动产生的现金流量

筹资活动产生的现金流量包括吸收投资收到的现金、子公司吸收少数股东投资收到的现金、取得借款收到的现金、收到其他与筹资活动有关的现金、非公开发行债券收到的现金、筹资活动现金流入差额（特殊报表科目）、筹资活动现金流入差额（合计平衡项目）、筹资活动现金流入小计、偿还债务支付的现金、分配股利、利润或偿付利息支付的现金、子公司支付给少数股东的股利、利润、支付其他与筹资活动有关的现金、筹资活动现金流出差额（特殊报表科目）、筹资活动现金流出差额（合计平衡项目）、筹资活动现金流出小计、筹资活动产生的现金流量净额差额（合计平衡项目）、筹资活动产生的现金流量净额、汇率变动对现金的影响、直接法-现金及现金等价物净增加额差额（特殊报表科目）、直接法-现金及现金等价物净增加额差额（合计平衡项目）、现金及现金等价物净增加额、期初现金及现金等价物余额、期末现金及现金等价物余额等字段数据类型，应满足表A.92的要求。

表 A.92 筹资活动产生的现金流量

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明吸收投资收到的现金 | cash_received_for_attracted_investment | — | DECIMAL | 18,6 | 不必填 | —子公司吸收少数股东投资收到的现金 | cash_received_investment_minority_shareholders_to_subsidiaries | — | DECIMAL | 18,6 | 不必填 | —取得借款收到的现金 | cash_raised_from_loans | — | DECIMAL | 18,6 | 不必填 | —收到其他与筹资活动有关的现金 | cash_received_from_other_financing_activities | — | DECIMAL | 18,6 | 不必填 | —非公开发行债券收到的现金 | cash_proceeds_of_bond_issue | — | DECIMAL | 18,6 | 不必填 | —筹资活动现金流入差额(特殊报表科目) | diff_CFF_in_special_items | — | DECIMAL | 18,6 | 不必填 | —筹资活动现金流入差额(合计平衡项目) | diff_CFF_in_balance_items | — | DECIMAL | 18,6 | 不必填 | —筹资活动现金流入小计 | total_CFF_in | — | DECIMAL | 18,6 | 不必填 | —偿还债务支付的现金 | cash_debt_repayment | — | DECIMAL | 18,6 | 不必填 | —分配股利、利润或偿付利息支付的现金 | cash_distribution_of_dividend_profit_or_interest_payment | — | DECIMAL | 18,6 | 不必填 | —子公司支付给少数股东的股利、利润 | dividend_profit_paid_minority_shareholders_from_subsidiaries | — | DECIMAL | 18,6 | 不必填 | —支付其他与筹资活动有关的现金 | including_other_financing_cash_outflow | — | DECIMAL | 18,6 | 不必填 | —筹资活动现金流出差额(特殊报表科目) | diff_CFF_out_special_items | — | DECIMAL | 18,6 | 不必填 | —筹资活动现金流出差额(合计平衡项目) | diff_CFF_out_balance_items | — | DECIMAL | 18,6 | 不必填 | —筹资活动现金流出小计 | total_CFF_out | — | DECIMAL | 18,6 | 不必填 | —筹资活动产生的现金流量净额差额(合计平衡项目) | diff_CFF_balance_items | — | DECIMAL | 18,6 | 不必填 | —筹资活动产生的现金流量净额 | CFF | — | DECIMAL | 18,6 | 不必填 | —汇率变动对现金的影响 | effect_of_foreign_exchange_rate_changes_on_cash | — | DECIMAL | 18,6 | 不必填 | —直接法-现金及现金等价物净增加额差额(特殊报表科目) | net_increase_cash_and_cash_equivalents_direct_special_items | — | DECIMAL | 18,6 | 不必填 | —直接法-现金及现金等价物净增加额差额(合计平衡项目) | net_increase_cash_and_cash_equivalents_direct_balance_items | — | DECIMAL | 18,6 | 不必填 | —现金及现金等价物净增加额 | balance_of_cash_and_cash_equivalents_beginning_of_the_period | — | DECIMAL | 18,6 | 不必填 | —期初现金及现金等价物余额 | balance_of_cash_and_cash_equivalents_beginning_of_the_period | — | DECIMAL | 18,6 | 不必填 | —期末现金及现金等价物余额 | balance_of_cash_and_cash_equivalents_end_of_the_period | — | DECIMAL | 18,6 | 不必填 | —

## A.8.3.4.4 补充材料

补充材料包括净利润、（加）资产减值准备、信用减值损失、固定资产折旧、油气资产折耗、生产性生物资产折旧、无形资产摊销、使用权资产折旧、长期待摊费用摊销、待摊费用减少、预提费用增加、处置固定资产、无形资产和其他长期资产的损失、固定资产报废损失、公允价值变动损失、财务费用、投资损失、递延所得税资产减少、递延所得税负债增加、存货的减少、经营性应收项目的减少、经营性应付项目的增加、未确认的投资损失、其他、间接法-经营活动现金流量净额差额（特殊报表科目）、间接法-经营活动现金流量净额差额（合计平衡项目）、间接法-经营活动产生的现金流量净额、债务转为资本、一年内到期的可转换公司债券、融资租入固定资产、现金的期末余额、（减）现金的期初余额、（加）现金等价物的期末余额、（减）现金等价物的期初余额、（加）间接法-现金净增加额差额（特殊报表科目）、间接法-现金净增加额差额（合计平衡项目）、间接法-现金及现金等价物净增加额等字段数据类型，应满足表A.93的要求。

表 A.93 补充材料

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明净利润 | NP | — | DECIMAL | 18,6 | 不必填 | —(加)资产减值准备 | depreciation_reserve_of_assets | — | DECIMAL | 18,6 | 不必填 | —信用减值损失 | impairment_losses_on_goodwill | — | DECIMAL | 18,6 | 不必填 | —固定资产折旧、油气资产折耗、生产性生物资产折旧 | depreciation_charge | — | DECIMAL | 18,6 | 不必填 | —无形资产摊销 | amortization_of_intangible_assets | — | DECIMAL | 18,6 | 不必填 | —使用权资产折旧 | amortisation_cost_ROU_assets | — | DECIMAL | 18,6 | 不必填 | —长期待摊费用摊销 | amortization_of_LT_deferred_expenses | — | DECIMAL | 18,6 | 不必填 | —待摊费用减少 | decrease_in_deferred_expenses | — | DECIMAL | 18,6 | 不必填 | —预提费用增加 | increase_in_accrued_expenses | — | DECIMAL | 18,6 | 不必填 | —处置固定资产、无形资产和其他长期资产的损失 | losses_on_disposal_FA_IA_LTA | — | DECIMAL | 18,6 | 不必填 | —固定资产报废损失 | losses_on_discarding_FA | — | DECIMAL | 18,6 | 不必填 | —公允价值变动损失 | losses_on_fair_value_change | — | DECIMAL | 18,6 | 不必填 | —财务费用 | financial_expense | — | DECIMAL | 18,6 | 不必填 | —投资损失 | investment_losses | — | DECIMAL | 18,6 | 不必填 | —递延所得税资产减少 | decrease_of_deferred_income_tax_asset | — | DECIMAL | 18,6 | 不必填 | —递延所得税负债增加 | increase_of_deferred_income_tax_liabilities | — | DECIMAL | 18,6 | 不必填 | —存货的减少 | decrease_in_inventories | — | DECIMAL | 18,6 | 不必填 | —经营性应收项目的减少 | decrease_of_operating_receivables | — | DECIMAL | 18,6 | 不必填 | —经营性应付项目的增加 | increase_of_operating_payables | — | DECIMAL | 18,6 | 不必填 | —未确认的投资损失 | unidentified_investment_loss | — | DECIMAL | 18,6 | 不必填 | —其他 | other_item | — | DECIMAL | 18,6 | 不必填 | —间接法-经营活动现金流量净额差额(特殊报表科目) | diff_CFO_indirect_special_items | — | DECIMAL | 18,6 | 不必填 | —间接法-经营活动现金流量净额差额(合计平衡项目) | diff_CFO_indirect_balance_items | — | DECIMAL | 18,6 | 不必填 | —间接法-经营活动产生的现金流量净额 | CFO_indirect_balance_items | — | DECIMAL | 18,6 | 不必填 | —债务转为资本 | debt_converted_to_share_capital | — | DECIMAL | 18,6 | 不必填 | —一年内到期的可转换公司债券 | convertible_bonds_mature_within_one_year | — | DECIMAL | 18,6 | 不必填 | —融资租入固定资产 | FA_acquired_under_financ e_leases | — | DECIMAL | 18,6 | 不必填 | —现金的期末余额 | cash_end_of_the_period | — | DECIMAL | 18,6 | 不必填 | —(减)现金的期初余额 | cash_beginning_of_the_period | — | DECIMAL | 18,6 | 不必填 | —(加)现金等价物的期末余额 | cash_equivalents_end_of_the_period | — | DECIMAL | 18,6 | 不必填 | —(减)现金等价物的期初余额 | cash_equivalents_beginning_of_the_period | — | DECIMAL | 18,6 | 不必填 | —(加)间接法-现金净增加额差额(特殊报表科目) | diff_net_increase_cash_indirect_special_items | — | DECIMAL | 18,6 | 不必填 | —间接法-现金净增加额差额(合计平衡项目) | diff_net_increase_cash_indirect_balance_items | — | DECIMAL | 18,6 | 不必填 | —间接法-现金及现金等价物净增加额 | net_increase_cash_and_cash_equivalents_indirect | — | DECIMAL | 18,6 | 不必填 | —

## A.9 监管模型设计

## A.9.1 基本信息

基本信息包括交易市场主体引用、信息类型等字段数据类型，应满足表A.94的要求。

表 A.94 基本信息

中文名称 | 英文名称 | 详细-说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明交易市场主体引用 | operating_institution_subject_ref | — | CHARACTER | 256 | 必填 | —信息类型 | info_type | — | NUMBER | — | 必填 | 枚举_监管报送信息类型

## A.9.2 业务规则及执行信息

业务规则及执行信息包括发布时间、生效时间、报告人主体引用、联系方式、报告时间、措施执行时间、规则类型、文件名称（链接文件）、具体内容、执行情况、备注等字段数据类型，应满足表A.95的要求。

表 A.95 业务规则及执行信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明发布时间 | publish_time | 此处应指日期,可填零点 | DATETIME | — | 不必填 | —生效时间 | effective_time | 此处应指日期,可填零点 | DATETIME | — | 不必填 | —报告人主体引用 | reporter_name_subject_ref | 报告人(运营机构) | CHARACTER | 256 | 不必填 | —联系方式 | contact_details | — | CHARACTER | 512 | 不必填 | —报告时间 | report_time | — | DATETIME | — | 不必填 | —措施执行时间 | execution_time | — | DATETIME | — | 不必填 | —规则类型 | business_rule_type | — | NUMBER | — | 不必填 | 枚举_业务规则文件类型文件名称(链接文件) | file_name | — | FILE_OBJECT | — | 不必填 | —具体内容 | file_content | — | CHARACTER | 1024 | 不必填 | —执行情况 | implementation | — | CHARACTER | 1024 | 不必填 | —备注 | remark | — | CHARACTER | 1024 | 不必填 | —

## A.9.3 地方法规政策文件及落实信息

地方法规政策文件及落实信息包括发布单位、发布单位主体引用、文号、文件类型、文件名称、发布时间、生效时间、政策落实情况、废止时间、备注等字段数据类型，应满足表A.96的要求。

表 A.96 地方法规政策文件及落实信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明发布单位 | releasing_organization_name | — | CHARACTER | 256 | 不必填 | —发布单位主体引用 | releasing_organization_subject_ref | — | CHARACTER | 256 | 不必填 | —文号 | document_number | — | CHARACTER | 256 | 不必填 | —文件类型 | file_type | — | CHARACTER | 256 | 不必填 | —文件名称 | file_name | — | FILE_OBJECT | — | 不必填 | —发布时间 | publish_time | 此处应指日期,可填零点 | DATETIME | — | 不必填 | —生效时间 | effective_time | 此处应指日期,可填零点 | DATETIME | — | 不必填 | —政策落实情况 | implementation | — | CHARACTER | 1024 | 不必填 | —废止时间 | expiry_time | — | DATETIME | — | 不必填 | —备注 | remark | — | CHARACTER | 1024 | 不必填 | —

## A.9.4 重大事项报告及措施信息

重大事项报告及措施信息包括报告人主体引用、联系方式、事件名称、报告时间、发生时间、地点、起因、目前状态、可能产生的影响及后果、已采取措施、拟进一步采取的措施、备注等字段数据类型，应满足表A.97的要求。

表 A.97 重大事项报告及措施信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明报告人主体引用 | reporter_name_subject_ref | 报告人(运营机构) | CHARACTER | 256 | 不必填 | —联系方式 | contact_details | — | CHARACTER | 512 | 不必填 | —事件名称 | major_events | — | CHARACTER | 256 | 不必填 | —报告时间 | report_time | 此处应指日期,可填零点 | DATETIME | — | 不必填 | —发生时间 | occurring_time | 此处应指日期,可填零点 | DATETIME | — | 不必填 | —地点 | occurring_place | — | CHARACTER | — | 不必填 | —起因 | occurring_cause | — | CHARACTER | 1024 | 不必填 | —目前状态 | current_status | — | CHARACTER | 1024 | 不必填 | —可能产生的影响及后果 | possible_consequences_influence | — | CHARACTER | 1024 | 不必填 | —已采取措施 | taken_measures | — | CHARACTER | 1024 | 不必填 | —拟进一步采取的措施 | next_measure s | — | CHARACTER | 1024 | 不必填 | —备注 | remark | — | CHARACTER | 1024 | 不必填 | —

## A.9.5 监管措施执行信息

监管措施执行信息包括报告人主体引用、联系方式、报告时间、采取的监管措施（文件链接）、监管机构名称、监管机构主体引用、违法违规、自律管理、监管措施对象、监管措施对象主体引用、违规情形、监管措施具体内容、采取监管措施时间、执行情况、备注等字段数据类型，应满足表A.98的要求。

表 A.98 监管措施执行信息

中文名称 | 英文名称 | 详细说明 | 数据类型 | 数据长度 | 是否必填 | 枚举值说明报告人主体引用 | reporter_name_subject_ref | 报告人(运营机构) | CHARACTER | 256 | 不必填 | —联系方式 | contact_details | — | CHARACTER | 512 | 不必填 | —报告时间 | report_time | 此处应指日期,可填零点 | DATETIME | — | 不必填 | —采取的监管措施(文件链接) | regulatory_measures_file | — | FILE_OBJECT | — | 不必填 | —监管机构名称 | regulator_name | — | CHARACTER | 256 | 不必填 | —监管机构主体引用 | regulator_subject_ref | — | CHARACTER | 256 | 不必填 | —违法违规 | violation_of_laws_regulations | — | NUMBER | — | 不必填 | 枚举_违法违规自律管理 | self_regulatory | 当信息类型为5-自律管理执行时必填 | NUMBER | — | 不必填 | 枚举_自律管理监管措施对象 | regulated_object_name | — | CHARACTER | 256 | 不必填 | —监管措施对象主体引用 | regulated_object_ref | — | CHARACTER | 256 | 不必填 | —违规情形 | violating_action | — | CHARACTER | 1024 | 不必填 | —监管措施具体内容 | sanction_content | — | CHARACTER | 1024 | 不必填 | —采取监管措施时间 | execution_time | — | DATETIME | — | 不必填 | —执行情况 | implementation | — | CHARACTER | 1024 | 不必填 | —备注 | remark | — | CHARACTER | 1024 | 不必填 | —

## A.10 枚举项信息

枚举项信息包括枚举\_主体类型、枚举\_币种类型、枚举\_企业所属行业分类、枚举\_境内外类别、枚举\_主体资质类别、枚举\_市场角色类型、枚举\_中介类型、枚举\_金融资质类型、枚举\_适当性类别、枚举\_机构性质、枚举\_法定类型、枚举\_经济类型、枚举\_股份制企业类型、枚举\_规模类型、枚举\_企业标签、枚举\_机构代码类型、枚举\_企业状态、枚举\_个人身份证件类型、枚举\_学历、枚举\_职业、枚举性别、枚举\_账户类型、枚举\_账户用途、枚举\_账户状态、枚举\_关联关系、枚举\_产品功能、枚举\_产品类型、枚举\_信息披露方式、枚举\_产品规模单位、枚举\_服务方分类、枚举\_资金用途类型、枚举\_投资产品类型、枚举\_备案许可类型、枚举\_非公开发行范围、枚举\_非公开发行类型、枚举\_非公开发行股份类别、枚举\_债权期限单位、枚举\_计息方式、枚举\_兑付方式、枚举\_主体信用评级、枚举\_债务重组、枚举\_转让状态、枚举\_转让范围、枚举\_摘牌类型、枚举\_摘牌原因、枚举\_市场类型、枚举\_交易场所类别、枚举\_转让类型、枚举\_转让协议类型、枚举\_资产托管状态、枚举\_转让资产类型、枚举\_登记对象类型、枚举\_登记事项类型、枚举\_登记权利类型、枚举\_权利登记单位、枚举\_登记确权状态、枚举\_确权方式、枚举\_持有状态、枚举\_持有权利类型、枚举\_业务来源、枚举\_权利类型、枚举\_股份性质、枚举\_基金投资人分类、枚举\_结算类型、枚举\_信披类型、枚举\_提报来源类型、枚举\_财报会计期间类型、枚举\_公告类型、枚举\_重大事件类型、枚举\_事项类型、枚举\_状态、枚举\_报表周期类型、枚举\_企业所属行业管理型分类、枚举\_监管报送信息类型、枚举\_违法违规、枚举\_自律管理、枚举\_所有制性质、枚举\_公司或机构的设立方式、枚举\_财报格式类型、枚举\_业务规则文件类型、枚举\_投资者类别、枚举\_普通投资者风险承受能力类别、枚举\_收入来源、枚举\_可支配年收入情况、枚举\_资产情况、枚举\_债务情况、枚举\_投资知识情况、枚举\_投资经验、枚举\_投资期限、枚举\_投资品种、枚举\_期望收益、枚举\_风险偏好、枚举\_可承受的损失、枚举\_历史沿革事件类型、枚举\_历史沿革事件子类、枚举\_资金用途子类、枚举\_增信方式、枚举\_增信方性质、枚举\_非公开发行方类型、枚举\_资金来源、枚举\_企业所属行业大类、枚举\_企业所属行业中类、枚举\_股权性质标签、枚举\_代持状态、枚举\_金融行业及相关工作经历年限、枚举\_汇率类型、枚举\_服务状态等字段数据类型，应满足表A.99的要求。

表 A.99 枚举项信息

枚举项 | 枚举值 | 说明枚举_主体类型 | 1 | 机构2 | 个人枚举_币种类型 | 156 | 人民币840 | 美元978 | 欧元344 | 港币枚举_企业所属行业分类 | 0 | 空值1 | 采矿业2 | 制造业枚举_企业所属行业分类 | 3 | 电力、热力、燃气及水生产和供应业4 | 建筑业5 | 批发和零售业6 | 交通运输、仓储和邮政业7 | 住宿和餐饮业8 | 信息传输、软件和信息技术服务业9 | 金融业10 | 房地产业11 | 租赁和商务服务业12 | 科学研究和技术服务业13 | 水利、环境和公共设施管理业14 | 居民服务、修理和其他服务业15 | 教育16 | 卫生和社会工作17 | 文化、体育和娱乐业18 | 综合19 | 农、林、牧、渔业255 | 其他枚举_境内外类别 | 0 | 空值1 | 境内2 | 境外255 | 其他枚举_主体资质类别 | 0 | 空值1 | 市场角色2 | 金融资质3 | 账户资质255 | 其他枚举_市场角色类型 | 0 | 空值1 | 服务企业2 | 融资方3 | 投资方4 | 中介机构5 | 登记结算机构6 | 托管机构7 | 交易市场/运营机构8 | 普通服务用户9 | 证券业协会10 | 第三方托管机构11 | 全国中小企业股份转让系统枚举_市场角色类型 | 12 | 机构间私募产品报价与服务系统30 | 证券业协会会员31 | 证券业协会法定会员32 | 证券业协会普通会员33 | 证券业协会特别会员40 | 运营机构会员255 | 其他枚举_中介类型 | 0 | 空值1 | 推荐业务资格2 | 财务顾问3 | 受托管理人4 | 专业服务业务资格5 | 审计6 | 法律7 | 评估8 | 转让服务业务资格9 | 代理开户10 | 居间介绍11 | 投资咨询12 | 担保机构13 | 承销机构255 | 其他枚举_金融资质类型 | 0 | 空值1 | 证券公司及子公司2 | 证券公司资产管理产品3 | 基金管理公司及子公司4 | 基金管理公司及子公司产品5 | 期货公司及子公司6 | 期货公司及子公司产品7 | 商业银行8 | 银行理财产品9 | 保险公司10 | 保险产品11 | 信托投资公司12 | 信托产品13 | 财务公司14 | 依法登记的私募基金管理机构15 | 依法备案的私募证券基金16 | 社保基金枚举_金融资质类型 | 17 | 企业年金18 | 社会公益基金19 | 财务顾问机构20 | 资信评级机构21 | 资产评估机构22 | 会计师事务所23 | 小额贷款公司24 | 金融租赁公司25 | 社会众筹机构26 | 商业保理公司27 | 金融资产管理公司28 | 融资担保公司29 | 典当行30 | 投资咨询机构31 | 符合条件的法人或其他组织32 | 依法备案的私募股权基金255 | 其他枚举_适当性类别 | 0 | 空值1 | 合格2 | 豁免255 | 其他枚举_机构性质 | 0 | 空值1 | 企业2 | 国家行政机关3 | 事业单位4 | 合作组织5 | 社会团体6 | 农民专业合作社7 | 个体工商255 | 其他枚举_法定类型 | 0 | 空值1 | 合伙企业2 | 独资企业3 | 公司企业255 | 其他枚举_经济类型 | 0 | 空值1 | 国有经济2 | 集体经济3 | 私营经济枚举_经济类型 | 4 | 联营经济5 | 股份制经济6 | 外商投资经济7 | 港澳台投资经济255 | 其他经济枚举_股份制企业类型 | 0 | 空值1 | 有限责任公司2 | 股份有限公司255 | 其他枚举_规模类型 | 0 | 空值1 | 大型企业2 | 中型企业3 | 小型企业4 | 微型企业255 | 其他枚举_企业标签 | 0 | 空值1 | 专精特新小巨人2 | 专精特新中小企业3 | 创新型中小企业4 | 科技型中小企业5 | 国家高新技术企业6 | 万人计划7 | 上市公司系8 | 专利创业项目9 | 专利巨头10 | 世界500强企业11 | 中国500强企业12 | 中国专利奖13 | 中国民营企业500强14 | 中国青年科技奖15 | 中央企业16 | 制造业单项冠军17 | 千人计划18 | 双一流19 | 国家科技奖20 | 国家科技重大专项21 | 国家级研发平台22 | 国家重点研发计划23 | 大专院校主管部门枚举_企业标签 | 24 | 头部资本25 | 技术先进型服务企业26 | 技术创新示范企业27 | 有专利28 | 有产学研合作29 | 有标准必要专利30 | 有海外布局31 | 独角兽32 | 百人计划33 | 瞪羚企业34 | 知识产权海关备案35 | 连续获投36 | 长江学者37 | 隐形冠军38 | 院士39 | 专利破零40 | 专精特新企业41 | 地方专利奖42 | 有专利纠纷43 | 有专利许可44 | 有专利质押45 | 有专利转让46 | 有技术高管47 | 有高价值发明专利48 | 标准制定单位49 | 被技术借鉴252 | “专精特新”专板企业253 | 上市后备企业254 | 无标签255 | 其他枚举_机构代码类型 | 0 | 空值1 | 统一社会信用代码2 | 组织机构代码证3 | 营业执照4 | 税务登记证255 | 其他枚举_企业状态 | 0 | 空值1 | 存续2 | 在业枚举_企业状态 | 3 | 吊销4 | 注销5 | 迁入6 | 迁出7 | 停业8 | 清算255 | 其他枚举_个人身份证件类型 | 0 | 空值1 | 身份证2 | 护照3 | 港澳居民来往内地通行证4 | 户口本5 | 台胞证6 | 香港永久性居民身份证7 | 澳门居民身份证255 | 其他枚举_学历 | 0 | 空值1 | 博士2 | 硕士3 | 学士4 | 大专5 | 中专6 | 高中7 | 初中及以下255 | 其他枚举_职业 | 0 | 空值1 | 党政机关工作人员2 | 企业事业单位职工3 | 农民4 | 个体工商户5 | 学生6 | 无业255 | 其他枚举_性别 | 1 | 男2 | 女枚举_账户类型 | 0 | 空值1 | 证券账户2 | 资金账户枚举_账户类型 | 3 | 游客账户255 | 其他枚举_账户用途 | 0 | 空值1 | 股份/股权2 | 债券4 | 可用金/保证金255 | 其他枚举_账户状态 | 1 | 正常2 | 注销3 | 冻结4 | 未实名认证枚举_关联关系 | 0 | 空值1 | 资金账户与证券账户关联枚举_产品功能 | 0 | 空值1 | 非公开发行融资2 | 挂牌3 | 托管4 | 转板255 | 其他枚举_产品类型 | 0 | 空值1 | 私募股权2 | 私募股份3 | 可转债/合规发行的其他债券品种255 | 其他枚举_信息披露方式 | 0 | 空值1 | 非公开披露2 | 定向披露3 | 公开披露255 | 其他枚举_产品规模单位 | 0 | 空值1 | 货币价值(元)2 | 基金份额(份)3 | 债权(张)4 | 股数(股)5 | 理财产品份额(份)255 | 其他枚举_服务方分类 | 0 | 空值1 | 登记机构2 | 持续服务机构3 | 推荐商4 | 信披义务人5 | 托管机构6 | 承销机构7 | 保荐机构8 | 管理人9 | 受托管理人10 | 担保机构11 | 资产评估机构12 | 律师事务所13 | 会计师事务所14 | 增信机构15 | 信用评级机构16 | 交易市场/运营机构255 | 其他枚举_资金用途类型 | 0 | 空值1 | 经营类2 | 投资类255 | 其他枚举_投资产品类型 | 0 | 空值1 | 权益类产品2 | 商品及金融衍生品类产品3 | 混合类产品4 | 固定收益类产品255 | 其他枚举_备案许可类型 | 0 | 空值1 | 产品注册2 | 产品备案3 | 产品审核255 | 其他枚举_非公开发行范围 | 0 | 空值1 | 普通2 | 定向255 | 其他枚举_非公开发行类型 | 0 | 空值1 | 首次枚举_非公开发行类型 | 2 | 增发255 | 其他枚举_非公开发行股份类别 | 0 | 空值1 | 自然人股2 | 国家股3 | 国有法人股4 | 社会法人股5 | 非法人机构股6 | 外资法人股7 | 外资自然人股255 | 其他枚举_债权期限单位 | 0 | 空值1 | 年2 | 月3 | 日255 | 其他枚举_计息方式 | 0 | 空值1 | act/3652 | act/3603 | act/1804 | 按月计息255 | 其他枚举_兑付方式 | 0 | 空值1 | 按月付息,到期还本2 | 按季付息,到期还本3 | 按半年付息,到期还本4 | 按年付息,到期还本5 | 到期还本付息6 | 等额本金7 | 等额本息255 | 其他枚举_主体信用评级 | 0 | 空值1 | AAA2 | AA+3 | AA4 | AA-5 | A+6 | A7 | A-枚举_主体信用评级 | 8 | BBB+9 | BBB10 | BBB-11 | BB+12 | BB13 | BB-14 | B+15 | B16 | B-17 | CCC18 | CC19 | C20 | 0255 | 其他枚举_债务重组 | 0 | 空值1 | 以资产清偿债务2 | 将债务转为权益工具3 | 调整债务本金4 | 改变债务利息5 | 变更还款期限255 | 其他枚举_转让状态 | 1 | 挂牌2 | 摘牌枚举_转让范围 | 0 | 空值1 | 普通2 | 定向255 | 其他枚举_摘牌类型 | 0 | 空值1 | 自愿终止2 | 强制终止255 | 其他枚举_摘牌原因 | 0 | 空值1 | 直接退市2 | 转板3 | 被上市公司或新三板挂牌公司收购兼并255 | 其他枚举_市场类型 | 0 | 空值1 | 上交所主板枚举_市场类型 | 2 | 上交所科创板3 | 深交所主板4 | 深交所创业板5 | 区域性股权市场6 | 北交所7 | 新三板基础层8 | 新三板创新层9 | 香港证券交易所10 | 纽约证券交易所11 | 纳斯达克交易所12 | 伦敦证券交易所13 | 欧洲证券交易所14 | 东京证券交易所15 | 新加坡证券交易所255 | 其他枚举_交易场所类别 | 0 | 空值1 | 区域性股权市场255 | 其他枚举_转让类型 | 0 | 空值1 | 非公开发行融资2 | 偿付回购3 | 转让4 | 证券转换5 | 非交易过户6 | 质押融资7 | 还款解质押8 | 介绍贷款融资9 | 介绍贷款还款255 | 其他枚举_转让协议类型 | 1 | 线上协议2 | 线下协议枚举_资产托管状态 | 0 | 空值1 | 股交中心登记托管2 | 未托管255 | 其他枚举_转让资产类型 | 0 | 空值1 | 私募股权2 | 私募股份3 | 可转债/合规发行的其他债券品种枚举_转让资产类型 | 6 | 理财产品7 | 知识产权255 | 其他枚举_登记对象类型 | 1 | 权利登记2 | 名册登记枚举_登记事项类型 | 0 | 空值1 | 托管登记(包含托管和解托管)2 | 转让登记255 | 其他枚举_登记权利类型 | 0 | 空值1 | 财产权利2 | 质权3 | 抵押权255 | 其他枚举_权利登记单位 | 0 | 空值1 | 货币价值(元)2 | 基金份额(份)3 | 债权(张)4 | 股数(股)5 | 理财产品份额(份)255 | 其他枚举_登记确权状态 | 0 | 空值1 | 确权2 | 未确权255 | 其他枚举_确权方式 | 0 | 空值1 | 权利人确权2 | 义务人确权3 | 第三方确权255 | 其他枚举_持有状态 | 0 | 空值1 | 流通股2 | 非流通股255 | 其他枚举_持有权利类型 | 0 | 空值1 | 普通股2 | 优先股3 | 混合股股票255 | 其他枚举_业务来源 | 0 | 空值1 | 托管2 | 解托管3 | 买入4 | 卖出5 | 配股6 | 红股7 | 质押8 | 解质押9 | 冻结10 | 解冻11 | 债转股12 | 减资255 | 其他枚举_权利类型 | 0 | 空值1 | 股权2 | 股份3 | 债权4 | 基金份额255 | 其他枚举_股份性质 | 0 | 空值1 | 无限售条件流通股2 | 已确权无限售条件流通股3 | 有限售条件的流通股4 | 高管锁定股5 | 个人类限售股6 | 机构类限售股255 | 其他枚举_基金投资人分类 | 0 | 空值1 | 普通投资人2 | 基金管理人255 | 其他枚举_结算类型 | 0 | 空值1 | 交易结算2 | 非交易结算3 | 产品收益255 | 其他枚举_信披类型 | 0 | 空值枚举_信披类型 | 1 | 企业信息2 | 审查信息3 | 监管信息4 | 企业报告5 | 企业公告6 | 企业重大事件7 | 企业诚信档案8 | 企业财务信息9 | 企业经营信息10 | 第三方拓展信息11 | 历史沿革12 | 中介业务开展信息13 | 风险处置255 | 其他枚举_提报来源类型 | 0 | 空值1 | 交易所2 | 监管机构3 | 中介机构4 | 企业(自身)5 | 政务机关6 | 金融机构7 | 征信机构8 | 数据服务企业255 | 其他枚举_财报会计期间类型 | 0 | 空值1 | 年报2 | 半年报3 | 一季报4 | 三季报255 | 其他枚举_公告类型 | 0 | 空值1 | 股票限售及解除限售2 | 公司基本信息变更3 | 非公开发行4 | 定期报告、会计差错更正5 | 权益分派6 | 股份冻结7 | 股东持股变动8 | 股东大会枚举_公告类型 | 9 | 设购售子公司或其他资产10 | 承诺书、追认会议决议11 | 股票申报及转让价格异常12 | 关联转让未回避表决13 | 更换中介机构、会所更名14 | 暂停转让、终止挂牌15 | 其他公告16 | 董监高、控股股东、实控人变更17 | 会议届次调整、更正255 | 其他枚举_重大事件类型 | 0 | 空值1 | 投资者资金存放、动用情形或者划转路径不符合《办法》第二十四条和省级人民政府实施细则、操作办法的规定2 | 证券(或股权)转让、结算的重大异常事件3 | 重大信息安全事件4 | 其他影响或者可能影响市场安全稳定运行、损害投资者合法权益的重大事件5 | 投资者在区域性股权市场内买卖证券的资金、投资者的证券被挪用255 | 其他枚举_事项类型 | 00000 | 空值10001 | 违法违规-机构-行政监管措施-责令改正10002 | 违法违规-机构-行政监管措施-监管谈话10003 | 违法违规-机构-行政监管措施-出具警示函10004 | 违法违规-机构-行政监管措施-责令公开说明10005 | 违法违规-机构-行政监管措施-责令参加培训10006 | 违法违规-机构-行政监管措施-责令定期报告10007 | 违法违规-机构-行政监管措施-认定为不适当人选10008 | 违法违规-机构-行政监管措施-暂不受理与行政许可有关的文件10009 | 违法违规-机构-行政监管措施-责令增加内部合规检查的次数10010 | 违法违规-机构-行政监管措施-公开谴责10011 | 违法违规-机构-行政监管措施-责令处分有关人员10012 | 违法违规-机构-行政监管措施-责令停止职权或解除职务10013 | 违法违规-机构-行政监管措施-责令更换董事、监事、高级管理人员或者限制其权利枚举_事项类型 | 10014 | 违法违规-机构-行政监管措施-撤销任职资格10015 | 违法违规-机构-行政监管措施-暂停核准新业务或者增设、收购营业性分支机构申请10016 | 违法违规-机构-行政监管措施-限制证券期货经营机构业务活动10017 | 违法违规-机构-行政监管措施-限制股东权利或者责令转让股权10018 | 违法违规-机构-行政监管措施-临时接管10019 | 违法违规-机构-行政监管措施-撤销、注销业务许可10020 | 违法违规-机构-行政监管措施-其他10101 | 违法违规-机构-行政处罚-责令改正10102 | 违法违规-机构-行政处罚-警告10103 | 违法违规-机构-行政处罚-没收违法所得、没收非法财物10104 | 违法违规-机构-行政处罚-罚款10105 | 违法违规-机构-行政处罚-吊销从业资格证书/撤销证券从业资格、期货从业资格10106 | 违法违规-机构-行政处罚-暂扣或吊销许可证10107 | 违法违规-机构-行政处罚-暂停或撤销资格/撤销董事、监管和高级管理人员任职资格10108 | 违法违规-机构-行政处罚-责令停业10109 | 违法违规-机构-行政处罚-责令关闭10110 | 违法违规-机构-行政处罚-其他10200 | 违法违规-机构-市场禁入-永久性10201 | 违法违规-机构-市场禁入-1年10202 | 违法违规-机构-市场禁入-2年10203 | 违法违规-机构-市场禁入-3年10204 | 违法违规-机构-市场禁入-4年10205 | 违法违规-机构-市场禁入-5年10206 | 违法违规-机构-市场禁入-6年10207 | 违法违规-机构-市场禁入-7年10208 | 违法违规-机构-市场禁入-8年10209 | 违法违规-机构-市场禁入-9年10210 | 违法违规-机构-市场禁入-10年11001 | 违法违规-个人-行政监管措施-责令改正11002 | 违法违规-个人-行政监管措施-监管谈话11003 | 违法违规-个人-行政监管措施-出具警示函11004 | 违法违规-个人-行政监管措施-责令公开说明11005 | 违法违规-个人-行政监管措施-责令参加培训枚举_事项类型 | 11006 | 违法违规-个人-行政监管措施-责令定期报告11007 | 违法违规-个人-行政监管措施-认定为不适当人选11008 | 违法违规-个人-行政监管措施-暂不受理与行政许可有关的文件11009 | 违法违规-个人-行政监管措施-责令增加内部合规检查的次数11010 | 违法违规-个人-行政监管措施-公开谴责11011 | 违法违规-个人-行政监管措施-责令处分有关人员11012 | 违法违规-个人-行政监管措施-责令停止职权或解除职务11013 | 违法违规-个人-行政监管措施-责令更换董事、监事、高级管理人员或者限制其权利11014 | 违法违规-个人-行政监管措施-撤销任职资格11015 | 违法违规-个人-行政监管措施-暂停核准新业务或者增设、收购营业性分支机构申请11016 | 违法违规-个人-行政监管措施-限制证券期货经营机构业务活动11017 | 违法违规-个人-行政监管措施-限制股东权利或者责令转让股权11018 | 违法违规-个人-行政监管措施-临时接管11019 | 违法违规-个人-行政监管措施-撤销、注销业务许可11020 | 违法违规-个人-行政监管措施-其他11101 | 违法违规-个人-行政处罚-责令改正11102 | 违法违规-个人-行政处罚-警告11103 | 违法违规-个人-行政处罚-没收违法所得、没收非法财物11104 | 违法违规-个人-行政处罚-罚款11105 | 违法违规-个人-行政处罚-吊销从业资格证书/撤销证券从业资格、期货从业资格11106 | 违法违规-个人-行政处罚-暂扣或吊销许可证11107 | 违法违规-个人-行政处罚-暂停或撤销资格/撤销董事、监管和高级管理人员任职资格11108 | 违法违规-个人-行政处罚-责令停业11109 | 违法违规-个人-行政处罚-责令关闭11110 | 违法违规-个人-行政处罚-其他11200 | 违法违规-个人-市场禁入-永久性11201 | 违法违规-个人-市场禁入-1年11202 | 违法违规-个人-市场禁入-2年11203 | 违法违规-个人-市场禁入-3年11204 | 违法违规-个人-市场禁入-4年11205 | 违法违规-个人-市场禁入-5年枚举_事项类型 | 11206 | 违法违规-个人-市场禁入-6年11207 | 违法违规-个人-市场禁入-7年11208 | 违法违规-个人-市场禁入-8年11209 | 违法违规-个人-市场禁入-9年11210 | 违法违规-个人-市场禁入-10年20001 | 自律管理-机构-自律管理措施-书面警示20002 | 自律管理-机构-自律管理措施-监管谈话20003 | 自律管理-机构-自律管理措施-要求限期改正20004 | 自律管理-机构-自律管理措施-要求公开更正、澄清或说明20005 | 自律管理-机构-自律管理措施-暂停证券账户交易20006 | 自律管理-机构-自律管理措施-限制证券账户交易20007 | 自律管理-机构-自律管理措施-其他20101 | 自律管理-机构-纪律处分措施-警告/批评20102 | 自律管理-机构-纪律处分措施-通报批评20103 | 自律管理-机构-纪律处分措施-公开谴责20104 | 自律管理-机构-纪律处分措施-认定为不适当人选20105 | 自律管理-机构-纪律处分措施-暂停或限制交易/取消交易权限20106 | 自律管理-机构-纪律处分措施-暂停或取消相关业务资格20107 | 自律管理-机构-纪律处分措施-暂停部分会员权利20108 | 自律管理-机构-纪律处分措施-暂停会员(或参与人)资格20109 | 自律管理-机构-纪律处分措施-取消会员(或参与人)资格20110 | 自律管理-机构-纪律处分措施-终止上市20111 | 自律管理-机构-纪律处分措施-暂停执业20112 | 自律管理-机构-纪律处分措施-停止执业20113 | 自律管理-机构-纪律处分措施-训诫枚举_事项类型 | 20114 | 自律管理-机构-纪律处分措施-其他21001 | 自律管理-个人-自律管理措施-书面警示21002 | 自律管理-个人-自律管理措施-监管谈话21003 | 自律管理-个人-自律管理措施-要求限期改正21004 | 自律管理-个人-自律管理措施-要求公开更正、澄清或说明21005 | 自律管理-个人-自律管理措施-暂停证券账户交易21006 | 自律管理-个人-自律管理措施-限制证券账户交易枚举_事项类型 | 21007 | 自律管理-个人-自律管理措施-其他21101 | 自律管理-个人-纪律处分措施-警告/批评21102 | 自律管理-个人-纪律处分措施-通报批评21103 | 自律管理-个人-纪律处分措施-公开谴责21104 | 自律管理-个人-纪律处分措施-认定为不适当人选21105 | 自律管理-个人-纪律处分措施-暂停或限制交易/取消交易权限21106 | 自律管理-个人-纪律处分措施-暂停或取消相关业务资格21107 | 自律管理-个人-纪律处分措施-暂停部分会员权利21108 | 自律管理-个人-纪律处分措施-暂停会员(或参与人)资格21109 | 自律管理-个人-纪律处分措施-取消会员(或参与人)资格21110 | 自律管理-个人-纪律处分措施-暂停执业21111 | 自律管理-个人-纪律处分措施-停止执业21112 | 自律管理-个人-纪律处分措施-训诫21113 | 自律管理-个人-纪律处分措施-其他枚举_状态 | 1 | 生效2 | 失效枚举_报表周期类型 | 0 | 空值1 | 年报2 | 半年报3 | 季报4 | 月报255 | 其他枚举_企业所属行业管理型分类 | 0 | 空值A | 农、林、牧、渔业B | 采矿业C | 制造业D | 电力、热力、燃气及水生产和供应业E | 建筑业F | 批发和零售业G | 交通运输、仓储和邮政业H | 住宿和餐饮业I | 信息传输、软件和信息技术服务业J | 金融业K | 房地产业L | 租赁和商务服务业M | 科学研究和技术服务业枚举_企业所属行业管理型分类 | N | 水利、环境和公共设施管理业0 | 居民服务、修理和其他服务业P | 教育Q | 卫生和社会工作R | 文化、体育和娱乐业S | 公共管理、社会保障和社会组织T | 国际组织255 | 其他枚举_监管报送信息类型 | 1 | 运营机构采取自律管理措施有关信息2 | 运营机构制定或修订完成的有关业务规则和自律管理规则3 | 发生影响或者可能影响区域性股权市场安全稳定运行、损害投资者合法权益的重大事件4 | 证监会规定的其他信息和资料枚举_违法违规 | 0 | 空值1 | 行政监管措施2 | 行政处罚3 | 市场禁入枚举_自律管理 | 0 | 空值1 | 自律管理措施2 | 纪律处分措施枚举_所有制性质 | 0 | 空值1 | 中央国有控股2 | 地方国有控股3 | 外资4 | 民营255 | 其他枚举_公司或机构的设立方式 | 0 | 空值1 | 子公司2 | 分支机构3 | 联营公司4 | 参股公司255 | 其他枚举_财报格式类型 | 0 | 空值10 | 合并财务报表(2019版)11 | 合并资产负债表(2019版)12 | 合并利润表(2019版)13 | 合并现金流量表(2019版)20 | 企业会计准则第33号——合并财务报表(2014)枚举_财报格式类型 | 30 | 运营机构财务概况表31 | 运营机构财务-利润简况32 | 运营机构财务-现金流简况33 | 运营机构财务-资产负债简况255 | 其他枚举_业务规则文件类型 | 0 | 空值10 | 挂牌类30 | 登记托管类40 | 信息披露类255 | 其他枚举_投资者类别 | 0 | 空值1 | 专业投资者2 | 普通投资者255 | 其他枚举_普通投资者风险承受能力类别 | 0 | 空值1 | C12 | C23 | C34 | C45 | C5枚举_收入来源 | 0 | 空值1 | 工资、劳务报酬2 | 生产经营所得3 | 利息、股息、转让等金融性资产收入4 | 出租、出售房地产等非金融性资产收入5 | 无固定收入255 | 其他枚举_可支配年收入情况 | 0 | 空值1 | 50万元以下2 | 50万元-100万元3 | 100万元-500万元4 | 500万元-1000万元5 | 1000万元以上255 | 其他枚举_资产情况 | 0 | 空值1 | 不超过50万元人民币2 | 50万-300万元人民币3 | 300万-1000万元人民币枚举_资产情况 | 4 | 1000万元人民币以上255 | 其他枚举_债务情况 | 0 | 空值1 | 没有2 | 长期定额债务10 | 短期信用债务12 | 相关借款255 | 其他枚举_投资知识情况 | 0 | 空值1 | 有限:基本没有金融产品方面的知识2 | 一般:对金融产品及相关风险具有基本的知识和理解3 | 丰富:对金融产品及相关风险具有丰富的知识和理解255 | 其他枚举_投资经验 | 0 | 空值1 | 除银行储蓄外,基本没有其他投资经验2 | 购买过债券、保险等理财产品3 | 参与过股票、基金等产品交易4 | 参与过权证、期货、期权等产品的交易255 | 其他枚举_投资期限 | 0 | 空值1 | 没有经验2 | 少于2年3 | 2-5年4 | 5-10年5 | 10年以上255 | 其他枚举_投资品种 | 0 | 空值1 | 债券、货币市场基金、债券基金等固定收益类投资品种2 | 股票、混合型基金、偏股型基金、股票型基金等权益类投资品种3 | 期货、期权及其他金融衍生品4 | 其他产品或服务255 | 其他枚举_期望收益 | 0 | 空值1 | 尽可能保证本金安全,不在乎收益率比较低2 | 产生一定的收益3 | 产生较多的收益4 | 实现资产大幅增长枚举_期望收益 | 5 | 扩充规模6 | 控制相关企业7 | 维持现有规模效益8 | 提高质量,降低成本9 | 应对经营风险10 | 承担社会义务255 | 其他枚举_风险偏好 | 0 | 空值1 | 避免风险,不希望本金损失,希望获得稳定回报2 | 保守投资,不希望本金损失,愿意承担一定幅度的收益波动3 | 寻求资金的较高收益和成长性,愿意为此承担有限本金损失4 | 希望赚取高回报,愿意为此承担较大本金损失255 | 其他枚举_可承受的损失 | 0 | 空值1 | 10%以内2 | 10%-30%3 | 30%-50%4 | 超过50%255 | 其他枚举_历史沿革事件类型 | 0 | 空值1 | 企业改制2 | 工商变更3 | 重大股权变动4 | 重大重组5 | 重大融资6 | 重大交易7 | 权益分派8 | 权益冻结9 | 股权回购10 | 上市计划关联事件255 | 其他枚举_历史沿革事件子类 | 0 | 空值1 | 有限公司改股份公司2 | 股份公司改有限公司3 | 债务重组4 | 并购重组5 | 分红6 | 派股枚举_历史沿革事件子类 | 7 | 质押8 | 冻结9 | 新三板挂牌10 | 交易所上市11 | 已过会未上市12 | 已申报IPO13 | 在辅导期14 | 地方上市后备企业15 | 新三板挂牌后已摘牌16 | 上市后已退市255 | 其他枚举_资金用途子类 | 0 | 空值1 | 项目投资2 | 补充流动资金3 | 补充资本金4 | 财务性投资5 | 偿还银行贷款6 | 对外发放贷款或借与他人7 | 房地产开发投资8 | 公司经营性活动9 | 基础设施建设10 | 研发资金11 | 资金周转255 | 其他枚举_增信方式 | 0 | 空值1 | 保证2 | 质押3 | 抵押4 | 承诺函5 | 担保6 | 到期回购7 | 信用255 | 其他枚举_增信方性质 | 0 | 空值1 | 地方国有企业2 | 非公益性事业单位3 | 国有企业(发行主体信用评级AA)4 | 金融机构5 | 其他一般企业法人枚举_增信方性质 | 6 | 其他一般企业法人及其他有清偿能力的组织或自然人7 | 其他有清偿能力的组织或自然人8 | 商业性担保机构9 | 上市公司10 | 政策性担保机构11 | 政府融资平台12 | 母公司13 | 全体股东14 | 自然人255 | 其他枚举_非公开发行方类型 | 0 | 空值1 | 一般经营性企业2 | 政府融资平台3 | 商业银行4 | 资产管理子公司5 | 信托公司6 | 证券公司7 | 期货公司8 | 风险管理子公司9 | 保险公司10 | 基金公司11 | 资产管理公司12 | 基金、保险代销公司15 | 投资公司(未取得许可)16 | 商业保理公司17 | 小额贷款公司18 | 融资租赁公司19 | 融资担保公司20 | 典当行21 | 区域性股权市场22 | 上市公司23 | 外资或合资企业24 | 合伙企业25 | 个体工商户26 | 自然人27 | 事业单位28 | 社会团体29 | 工会组织枚举_非公开发行方类型 | 30 | 公益、慈善组织32 | 基金公司专户子公司33 | 基金公司私募股权子公司255 | 其他枚举_资金来源 | 0 | 空值2 | 基金产品3 | 理财产品4 | 信托计划5 | 资管计划6 | 自有资金255 | 其他枚举_企业所属行业大类 | 0 | 空值1 | 农业2 | 林业3 | 畜牧业4 | 渔业5 | 农、林、牧、渔专业及辅助性活动6 | 煤炭开采和洗选业7 | 石油和天然气开采业8 | 黑色金属矿采选业9 | 有色金属矿采选业10 | 非金属矿采选业11 | 开采专业及辅助性活动12 | 其他采矿业13 | 农副食品加工业14 | 食品制造业15 | 酒、饮料和精制茶制造业16 | 烟草制品业17 | 纺织业18 | 纺织服装、服饰业19 | 皮革、毛皮、羽毛及其制品和制鞋业20 | 木材加工和木、竹、藤、棕、草制品业21 | 家具制造业22 | 造纸和纸制品业23 | 印刷和记录媒介复制业24 | 文教、工美、体育和娱乐用品制造业25 | 石油、煤炭及其他燃料加工业26 | 化学原料和化学制品制造业枚举_企业所属行业大类 | 27 | 医药制造业28 | 化学纤维制造业29 | 橡胶和塑料制品业30 | 非金属矿物制品业31 | 黑色金属冶炼和压延加工业32 | 有色金属冶炼和压延加工业33 | 金属制品业34 | 通用设备制造业35 | 专用设备制造业36 | 汽车制造业37 | 铁路、船舶、航空航天和其他运输设备制造业38 | 电气机械和器材制造业39 | 计算机、通信和其他电子设备制造业40 | 仪器仪表制造业41 | 其他制造业42 | 废弃资源综合利用业43 | 金属制品、机械和设备修理业44 | 电力、热力生产和供应业45 | 燃气生产和供应业46 | 水的生产和供应业47 | 房屋建筑业48 | 土木工程建筑业49 | 建筑安装业50 | 建筑装饰、装修和其他建筑业51 | 批发业52 | 零售业53 | 铁路运输业54 | 道路运输业55 | 水上运输业56 | 航空运输业57 | 管道运输业58 | 多式联运和运输代理业59 | 装卸搬运和仓储业60 | 邮政业61 | 住宿业62 | 餐饮业63 | 电信、广播电视和卫星传输服务64 | 互联网和相关服务枚举_企业所属行业大类 | 65 | 软件和信息技术服务业66 | 货币金融服务67 | 资本市场服务68 | 保险业69 | 其他金融业70 | 房地产业71 | 租赁业72 | 商务服务业73 | 研究和试验发展74 | 专业技术服务业75 | 科技推广和应用服务业76 | 水利管理业77 | 生态保护和环境治理业78 | 公共设施管理业79 | 土地管理业80 | 居民服务业81 | 机动车、电子产品和日用产品修理业82 | 其他服务业83 | 教育84 | 卫生85 | 社会工作86 | 新闻和出版业87 | 广播、电视、电影和录音制作业88 | 文化艺术业89 | 体育90 | 娱乐业255 | 其他枚举_企业所属行业中类 | 0 | 空值11 | 谷物种植12 | 豆类、油料和薯类种植13 | 棉、麻、糖、烟草种植14 | 蔬菜、食用菌及园艺作物种植15 | 水果种植16 | 坚果、含油果、香料和饮料作物种植17 | 中药材种植18 | 草种植及割草19 | 其他农业21 | 林木育种和育苗22 | 造林和更新枚举_企业所属行业中类 | 23 | 森林经营、管护和改培24 | 木材和竹材采运25 | 林产品采集31 | 牲畜饲养32 | 家禽饲养33 | 狩猎和捕捉动物39 | 其他畜牧业41 | 水产养殖42 | 水产捕捞51 | 农业专业及辅助性活动52 | 林业专业及辅助性活动53 | 畜牧专业及辅助性活动54 | 渔业专业及辅助性活动61 | 烟煤和无烟煤开采洗选62 | 褐煤开采洗选69 | 其他煤炭采选71 | 石油开采72 | 天然气开采81 | 铁矿采选82 | 锰矿、铬矿采选89 | 其他黑色金属矿采选91 | 常用有色金属矿采选92 | 贵金属矿采选93 | 稀有稀土金属矿采选101 | 土砂石开采102 | 化学矿开采103 | 采盐109 | 石棉及其他非金属矿采选111 | 煤炭开采和洗选专业及辅助性活动112 | 石油和天然气开采专业及辅助性活动119 | 其他开采专业及辅助性活动120 | 其他采矿业131 | 谷物磨制132 | 饲料加工133 | 植物油加工134 | 制糖业135 | 屠宰及肉类加工136 | 水产品加工枚举_企业所属行业中类 | 137 | 蔬菜、菌类、水果和坚果加工139 | 其他农副食品加工141 | 焙烤食品制造142 | 糖果、巧克力及蜜饯制造143 | 方便食品制造144 | 乳制品制造145 | 罐头食品制造146 | 调味品、发酵制品制造149 | 其他食品制造151 | 酒的制造152 | 饮料制造153 | 精制茶加工161 | 烟叶复烤162 | 卷烟制造169 | 其他烟草制品制造171 | 棉纺织及印染精加工172 | 毛纺织及染整精加工173 | 麻纺织及染整精加工174 | 丝绢纺织及印染精加工175 | 化纤织造及印染精加工176 | 针织或钩针编织物及其制品制造177 | 家用纺织制成品制造178 | 产业用纺织制成品制造181 | 机织服装制造182 | 针织或钩针编织服装制造183 | 服饰制造191 | 皮革鞣制加工192 | 皮革制品制造193 | 毛皮鞣制及制品加工194 | 羽毛(绒)加工及制品制造195 | 制鞋业201 | 木材加工202 | 人造板制造203 | 木质制品制造204 | 竹、藤、棕、草等制品制造211 | 木质家具制造212 | 竹、藤家具制造213 | 金属家具制造214 | 塑料家具制造枚举_企业所属行业中类 | 219 | 其他家具制造221 | 纸浆制造222 | 造纸223 | 纸制品制造231 | 印刷232 | 装订及印刷相关服务233 | 记录媒介复制241 | 文教办公用品制造242 | 乐器制造243 | 工艺美术及礼仪用品制造244 | 体育用品制造245 | 玩具制造246 | 游艺器材及娱乐用品制造251 | 精炼石油产品制造252 | 煤炭加工253 | 核燃料加工254 | 生物质燃料加工261 | 基础化学原料制造262 | 肥料制造263 | 农药制造264 | 涂料、油墨、颜料及类似产品制造265 | 合成材料制造266 | 专用化学产品制造267 | 炸药、火工及焰火产品制造268 | 日用化学产品制造271 | 化学药品原料药制造272 | 化学药品制剂制造273 | 中药饮片加工274 | 中成药生产275 | 兽用药品制造276 | 生物药品制品制造277 | 卫生材料及医药用品制造278 | 药用辅料及包装材料制造281 | 纤维素纤维原料及纤维制造282 | 合成纤维制造283 | 生物基材料制造291 | 橡胶制品业292 | 塑料制品业301 | 水泥、石灰和石膏制造枚举_企业所属行业中类 | 302 | 石膏、水泥制品及类似制品制造303 | 砖瓦、石材等建筑材料制造304 | 玻璃制造305 | 玻璃制品制造306 | 玻璃纤维和玻璃纤维增强塑料制品制造307 | 陶瓷制品制造308 | 耐火材料制品制造309 | 石墨及其他非金属矿物制品制造311 | 炼铁312 | 炼钢313 | 钢压延加工314 | 铁合金冶炼321 | 常用有色金属冶炼322 | 贵金属冶炼323 | 稀有稀土金属冶炼324 | 有色金属合金制造325 | 有色金属压延加工331 | 结构性金属制品制造332 | 金属工具制造333 | 集装箱及金属包装容器制造334 | 金属丝绳及其制品制造335 | 建筑、安全用金属制品制造336 | 金属表面处理及热处理加工337 | 搪瓷制品制造338 | 金属制日用品制造339 | 铸造及其他金属制品制造341 | 锅炉及原动设备制造342 | 金属加工机械制造343 | 物料搬运设备制造344 | 泵、阀门、压缩机及类似机械制造345 | 轴承、齿轮和传动部件制造346 | 烘炉、风机、包装等设备制造347 | 文化、办公用机械制造348 | 通用零部件制造349 | 其他通用设备制造业351 | 采矿、冶金、建筑专用设备制造352 | 化工、木材、非金属加工专用设备制造枚举_企业所属行业中类 | 353 | 食品、饮料、烟草及饲料生产专用设备制造354 | 印刷、制药、日化及日用品生产专用设备制造355 | 纺织、服装和皮革加工专用设备制造356 | 电子和电工机械专用设备制造357 | 农、林、牧、渔专用机械制造358 | 医疗仪器设备及器械制造359 | 环保、邮政、社会公共服务及其他专用设备制造361 | 汽车整车制造362 | 汽车用发动机制造363 | 改装汽车制造364 | 低速汽车制造365 | 电车制造366 | 汽车车身、挂车制造367 | 汽车零部件及配件制造371 | 铁路运输设备制造372 | 城市轨道交通设备制造373 | 船舶及相关装置制造374 | 航空、航天器及设备制造375 | 摩托车制造376 | 自行车和残疾人座车制造377 | 助动车制造378 | 非公路休闲车及零配件制造379 | 潜水救捞及其他未列明运输设备制造381 | 电机制造382 | 输配电及控制设备制造383 | 电线、电缆、光缆及电工器材制造384 | 电池制造385 | 家用电力器具制造386 | 非电力家用器具制造387 | 照明器具制造389 | 其他电气机械及器材制造391 | 计算机制造392 | 通信设备制造393 | 广播电视设备制造394 | 雷达及配套设备制造枚举_企业所属行业中类 | 395 | 非专业视听设备制造396 | 智能消费设备制造397 | 电子器件制造398 | 电子元件及电子专用材料制造399 | 其他电子设备制造401 | 通用仪器仪表制造402 | 专用仪器仪表制造403 | 钟表与计时仪器制造404 | 光学仪器制造405 | 衡器制造409 | 其他仪器仪表制造业411 | 日用杂品制造412 | 核辐射加工419 | 其他未列明制造业421 | 金属废料和碎屑加工处理422 | 非金属废料和碎屑加工处理431 | 金属制品修理432 | 通用设备修理433 | 专用设备修理434 | 铁路、船舶、航空航天等运输设备修理435 | 电气设备修理436 | 仪器仪表修理439 | 其他机械和设备修理业441 | 电力生产442 | 电力供应443 | 热力生产和供应451 | 燃气生产和供应业452 | 生物质燃气生产和供应业461 | 自来水生产和供应462 | 污水处理及其再生利用463 | 海水淡化处理469 | 其他水的处理、利用与分配471 | 住宅房屋建筑472 | 体育场馆建筑479 | 其他房屋建筑业481 | 铁路、道路、隧道和桥梁工程建筑482 | 水利和水运工程建筑483 | 海洋工程建筑枚举_企业所属行业中类 | 484 | 工矿工程建筑485 | 架线和管道工程建筑486 | 节能环保工程施工487 | 电力工程施工489 | 其他土木工程建筑491 | 电气安装492 | 管道和设备安装499 | 其他建筑安装业501 | 建筑装饰和装修业502 | 建筑物拆除和场地准备活动503 | 提供施工设备服务509 | 其他未列明建筑业511 | 农、林、牧、渔产品批发512 | 食品、饮料及烟草制品批发513 | 纺织、服装及家庭用品批发514 | 文化、体育用品及器材批发515 | 医药及医疗器材批发516 | 矿产品、建材及化工产品批发517 | 机械设备、五金产品及电子产品批发518 | 贸易经纪与代理519 | 其他批发业521 | 综合零售522 | 食品、饮料及烟草制品专门零售523 | 纺织、服装及日用品专门零售524 | 文化、体育用品及器材专门零售525 | 医药及医疗器材专门零售526 | 汽车、摩托车、零配件和燃料及其他动力销售527 | 家用电器及电子产品专门零售528 | 五金、家具及室内装饰材料专门零售529 | 货摊、无店铺及其他零售业531 | 铁路旅客运输532 | 铁路货物运输533 | 铁路运输辅助活动541 | 城市公共交通运输542 | 公路旅客运输543 | 道路货物运输544 | 道路运输辅助活动551 | 水上旅客运输枚举_企业所属行业中类 | 552 | 水上货物运输553 | 水上运输辅助活动561 | 航空客货运输562 | 通用航空服务563 | 航空运输辅助活动571 | 海底管道运输572 | 陆地管道运输581 | 多式联运582 | 运输代理业591 | 装卸搬运592 | 通用仓储593 | 低温仓储594 | 危险品仓储595 | 谷物、棉花等农产品仓储596 | 中药材仓储599 | 其他仓储业601 | 邮政基本服务602 | 快递服务609 | 其他寄递服务611 | 旅游饭店612 | 一般旅馆613 | 民宿服务614 | 露营地服务619 | 其他住宿业621 | 正餐服务622 | 快餐服务623 | 饮料及冷饮服务624 | 餐饮配送及外卖送餐服务629 | 其他餐饮业631 | 电信632 | 广播电视传输服务633 | 卫星传输服务641 | 互联网接入及相关服务642 | 互联网信息服务643 | 互联网平台644 | 互联网安全服务645 | 互联网数据服务649 | 其他互联网服务651 | 软件开发枚举_企业所属行业中类 | 652 | 集成电路设计653 | 信息系统集成和物联网技术服务654 | 运行维护服务655 | 信息处理和存储支持服务656 | 信息技术咨询服务657 | 数字内容服务659 | 其他信息技术服务业661 | 中央银行服务662 | 货币银行服务663 | 非货币银行服务664 | 银行理财服务665 | 银行监管服务671 | 证券市场服务672 | 公开募集证券投资基金673 | 非公开募集证券投资基金674 | 期货市场服务675 | 证券期货监管服务676 | 资本投资服务679 | 其他资本市场服务681 | 人身保险682 | 财产保险683 | 再保险684 | 商业养老金685 | 保险中介服务686 | 保险资产管理687 | 保险监管服务689 | 其他保险活动691 | 金融信托与管理服务692 | 控股公司服务693 | 非金融机构支付服务694 | 金融信息服务695 | 金融资产管理公司699 | 其他未列明金融业701 | 房地产开发经营702 | 物业管理703 | 房地产中介服务704 | 房地产租赁经营709 | 其他房地产业711 | 机械设备经营租赁枚举_企业所属行业中类 | 712 | 文体设备和用品出租713 | 日用品出租721 | 组织管理服务722 | 综合管理服务723 | 法律服务724 | 咨询与调查725 | 广告业726 | 人力资源服务727 | 安全保护服务安全服务728 | 会议、展览及相关服务729 | 其他商务服务业731 | 自然科学研究和试验发展732 | 工程和技术研究和试验发展733 | 农业科学研究和试验发展734 | 医学研究和试验发展735 | 社会人文科学研究741 | 气象服务742 | 地震服务743 | 海洋服务744 | 测绘地理信息服务745 | 质检技术服务746 | 环境与生态监测检测服务747 | 地质勘查748 | 工程技术与设计服务749 | 工业与专业设计及其他专业技术服务751 | 技术推广服务752 | 知识产权服务753 | 科技中介服务754 | 创业空间服务759 | 其他科技推广服务业761 | 防洪除涝设施管理762 | 水资源管理763 | 天然水收集与分配764 | 水文服务769 | 其他水利管理业771 | 生态保护772 | 环境治理业枚举_企业所属行业中类 | 781 | 市政设施管理782 | 环境卫生管理783 | 城乡市容管理784 | 绿化管理785 | 城市公园管理786 | 游览景区管理791 | 土地整治服务792 | 土地调查评估服务793 | 土地登记服务794 | 土地登记代理服务799 | 其他土地管理服务801 | 家庭服务802 | 托儿所服务803 | 洗染服务804 | 理发及美容服务805 | 洗浴和保健养生服务806 | 摄影扩印服务807 | 婚姻服务808 | 殡葬服务809 | 其他居民服务业811 | 汽车、摩托车等修理与维护812 | 计算机和办公设备维修813 | 家用电器修理819 | 其他日用产品修理业821 | 清洁服务822 | 宠物服务829 | 其他未列明服务业831 | 学前教育832 | 初等教育833 | 中等教育834 | 高等教育835 | 特殊教育839 | 技能培训、教育辅助及其他教育841 | 医院842 | 基层医疗卫生服务843 | 专业公共卫生服务849 | 其他卫生活动851 | 提供住宿社会工作852 | 不提供住宿社会工作枚举_企业所属行业中类 | 861 | 新闻业862 | 出版业871 | 广播872 | 电视873 | 影视节目制作874 | 广播电视集成播控875 | 电影和广播电视节目发行876 | 电影放映877 | 录音制作881 | 文艺创作与表演882 | 艺术表演场馆883 | 图书馆与档案馆884 | 文物及非物质文化遗产保护885 | 博物馆886 | 烈士陵园、纪念馆887 | 群众文体活动889 | 其他文化艺术业891 | 体育组织892 | 体育场地设施管理893 | 健身休闲活动899 | 其他体育901 | 室内娱乐活动902 | 游乐园903 | 休闲观光活动904 | 彩票活动905 | 文化体育娱乐活动与经纪代理服务文化活动服务909 | 其他娱乐业910 | 中国共产党机关921 | 国家权力机构922 | 国家行政机构923 | 人民法院和人民检察院929 | 其他国家机构931 | 人民政协932 | 民主党派941 | 基本保险942 | 补充保险949 | 其他社会保障951 | 群众团体枚举_企业所属行业中类 | 952 | 社会团体953 | 基金会954 | 宗教组织961 | 社区居民自治组织962 | 村民自治组织970 | 国际组织255 | 其他枚举_股权性质标签 | 0 | 空值1 | 发起人股2 | 定增股3 | 内部职工股4 | 高管股5 | 认缴未出资6 | 承诺人股7 | 股权激励股255 | 其他枚举_代持状态 | 0 | 空值1 | 代持2 | 未代持255 | 其他枚举_金融行业及相关工作经历年限 | 0 | 空值1 | 没有经验2 | 少于2年3 | 2-5年4 | 5-10年5 | 10年以上255 | 其他枚举_汇率类型 | 0 | 空值1 | 固定汇率2 | 浮动汇率255 | 其他枚举_服务状态 | 1 | 服务中2 | 停止服务

## A.11 预定义类型信息

预定义类型信息包括文件对象类型、枚举类型、文件对象数组、枚举值集合，应满足表A.100的要求。

表 A.100 预定义类型信息

预定义类型 | 类型中文名称 | 字段中文描述 | 字段英文名称 | 是否必填 | 说明FILE_OBJECT | 文件对象类型 | 文件编号 | file_number | 必填 | —文件名称 | file_name | 必填 | 含格式扩展名文件地址 | uri | 必填 | 文件地址为ossuri文件摘要算法 | algorithm_type | 必填 | 类型:枚举值number,enum value:"1-MD5,2-SHA128,3-SHA256,4-SM3"文件hash | hash | 必填 | MD5 Hash文件用途概述 | summary | 不必填 | 200字以内文件有效期 | term_of_validity | 不必填 | yyyy-MM-ddENUM | 枚举类型 | 枚举值 | enum_value | 必填 | 枚举的合法值,数值型或字符型枚举值属性 | enum_attribute | 必填 | 枚举值的属性,字符型枚举值深度(级别) | enum_depth | 不必填 | 枚举值序列的层(或有),例:行业枚举值排序号(同级别) | enum_sequence | 不必填 | 同层级枚举值属性的顺序(或有),例:行业FILE_OBJECT_ARRAY | 文件对象数组 | — | — | — | 由文件对象型FILE_OBJECT数据构成的集合ENUM_SET | 枚举值集合 | — | — | — | 多个枚举数据

## 参 考 文 献

[1] JR/T 0193 区块链技术金融应用评估规则

[2] 中国证券监督管理委员会令[2016]130号-《证券期货投资者适当性管理办法》

[3] 中国证券监督管理委员会令[2014]105号-《私募投资基金监督管理暂行办法》
