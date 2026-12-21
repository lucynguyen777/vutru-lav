"""Public rendering entry point for a named asset, scene, or camera."""
import re
from PIL import ImageDraw
from engine.canvas import Stage, Prop, WHITE, ICE, font
from pipeline.inventory import inventory
from assets.space_gear_qa import GEAR_IDS, BUILDERS as GEAR_BUILDERS, gear_stage
from assets.inner_planet_qa import LABELS as INNER_LABELS, draw_planet, render_planet
from assets.giants_qa import LABELS as GIANT_LABELS, giant_image

from assets.galaxy_pair import LABELS as GALAXY_LABELS, disc_stage

from types import SimpleNamespace
from assets.early_universe_qa import LABELS as EARLY_LABELS, early_universe_image
from assets.enceladus_qa import (LABELS as ENCELADUS_LABELS, stage_for_asset as enceladus_stage,
                                  draw_enceladus, draw_plume_prop, draw_section_prop)

from assets.vlti_gear_qa import LABELS as EXPEDITION_LABELS, BUILDERS as EXPEDITION_BUILDERS, expedition_stage

from assets.reference_views import LABELS as REFERENCE_LABELS, halo_view

from assets.titan_shore import LABELS as TITAN_LABELS, titan_view

from assets.mars_vt08_qa import (LABELS as MARS08_LABELS, standalone as mars08_standalone,
                                  draw_sediment, draw_crater)
from assets.bennu_qa import LABELS as BENNU_LABELS, PROP_BUILDERS as BENNU_BUILDERS, bennu_stage
from assets.lensing_qa import LABELS as LENSING_LABELS, lensing_image

from assets.stellar_views import LABELS as STELLAR_LABELS, stellar_view

from assets.stellar_hole_qa import LABELS as HOLE_LABELS, stellar_hole_image
from assets.geology_vt13_qa import LABELS as GEOLOGY13_LABELS, stromatolite, specimen_stage
from assets.titan_atmosphere_qa import (LABELS as TITAN_ATMO_LABELS, render_static as titan_atmo_static,
                                       draw_clouds, draw_dune_sample)

from assets.trappist_qa import (LABELS as TRAPPIST_LABELS, stage_for_planet as trappist_planet,
                                 trappist_image, world_planet as draw_trappist)

from assets.kpg_geology_qa import LABELS as KPG_LABELS, kpg_image
from assets.spectra_vt17_qa import LABELS as SPECTRA17_LABELS, spectra_image
from assets.venus_mercury_qa import LABELS as VT15_CLIMATE_LABELS, diagram_stage as greenhouse_stage

from assets.moon_hubble import LABELS as MOON_HUBBLE_LABELS, moon_hubble_image, draw_moon

from assets.trappist_outer_qa import (CONCEPTS as TRAPPIST_OUTER_CONCEPTS,
    LABELS as TRAPPIST_OUTER_LABELS, stage_for_outer, world_outer)
from assets.whale_vt19_qa import (LABELS as WHALE19_LABELS, BUILDS as WHALE19_BUILDERS,
    fossil_tray as whale_fossil_tray, plate as whale_plate,
    contrast_modern as whale_contrast, compare_limb as whale_limbs)
from assets.supernova_vt20_qa import LABELS as SN_LABELS, supernova_image

from assets.exhibit_vt16_22 import (LABELS as EXHIBIT_LABELS, exhibit_stage,
                                     triceratops, spectrometer)

from assets.ediacara_vt23_qa import (LABELS as EDIACARA23_LABELS, BUILDS as EDIACARA23_BUILDERS,
    fossil_comparison as ediacara_fossil_variants, plate as ediacara_plate)
from assets.neutron_vt24_qa import LABELS as NEUTRON_LABELS, neutron_image
from assets.transit_vt25_qa import (LABELS as TRANSIT25_LABELS, curve_stage as transit_curve,
    hardware_stage as transit_hardware, draw_photometer)

from assets.observatory_vt27_30 import LABELS as OBS_LABELS, observation_stage, draw_ligo

from assets.snowball_vt26_qa import (LABELS as SNOW26_LABELS, standalone as snow26_standalone,
    draw_ice_crystal, draw_striated_rock)
from assets.merger_vt27_qa import LABELS as MERGER_LABELS, merger_image
from assets.devonian_vt29_qa import (LABELS as DEVONIAN29_LABELS, BUILDS as DEVONIAN29_BUILDERS,
    single_plate as devonian_plate)

from assets.maps_scales_vt31 import LABELS as SCALE_LABELS, scale_stage

from assets.civil_orbiters_qa import LABELS as CIVIL_ORBITER_LABELS, BUILDS as CIVIL_ORBITERS, orbiters_stage
from assets.astronomy_vt34_35_qa import (LABELS as OBS3435_LABELS, proxima_stage, unknown_stage,
    radio_stage, proxima_prop, world_hypothetical, draw_radio_dish)
from assets.interstellar_vt37_qa import LABELS as INTERSTELLAR_LABELS, interstellar_image
from assets.microbes_vt13_33 import LABELS as MICRO_LABELS, render_micro, filament, microbe_shape

from assets.atmosphere_limb_qa import LABELS as ATM_LIMB_LABELS, scattering as atmosphere_limb

from assets.science_maps_vt28_33 import LABELS as MAPS28_LABELS, image as maps28_image

from assets.aves_vt36_qa import LABELS as AVES36_LABELS, BUILDS as AVES36_BUILDERS, portrait as aves_portrait

from assets.hominin_vt39_qa import LABELS as HOMININ39_LABELS, render_hominin

from assets.vt41_43_qa import NOTES as NOTES_4143, asset_image as image_4143

from assets.vt44_45_qa import LABELS as LABELS_4445, outer_image

from assets.vt45_46_qa import TITLES as TITLES_4546, preview as preview_4546

from assets.vt47_50_qa import TITLES as TITLES_4750, preview as preview_4750

NAMES = inventory()
SCIENCE_LABELS = {
    **ATM_LIMB_LABELS,
    **MICRO_LABELS,
    **MAPS28_LABELS,
    **AVES36_LABELS,
    **HOMININ39_LABELS,
    **GIANT_LABELS,
    **GALAXY_LABELS,
    **EXPEDITION_LABELS,
    **EARLY_LABELS,
    **ENCELADUS_LABELS,
    **REFERENCE_LABELS,
    **STELLAR_LABELS,
    **TRAPPIST_LABELS,
    **MOON_HUBBLE_LABELS,
    **EXHIBIT_LABELS,
    **OBS_LABELS,
    **SCALE_LABELS,
    **CIVIL_ORBITER_LABELS,
    **OBS3435_LABELS,
    **INTERSTELLAR_LABELS,
    **SNOW26_LABELS,
    **MERGER_LABELS,
    **DEVONIAN29_LABELS,
    **EDIACARA23_LABELS,
    **NEUTRON_LABELS,
    **TRANSIT25_LABELS,
    **TRAPPIST_OUTER_LABELS,
    **WHALE19_LABELS,
    **SN_LABELS,
    'CAM001': 'Toàn cảnh định vị · Khung tĩnh',
    'CAM002': 'Trung cảnh bám chủ thể · Chừa khoảng đón hướng',
    'CAM003': 'Cận cảnh · Tiến máy, không zoom',
    'CAM009': 'Nâng máy · Tách các lớp tiền cảnh và hậu cảnh',
    'CAM022': 'Góc xiên thấp · Tôn đường chân trời',
    'CAM024': 'Chuyển nét giữa hai mẫu · Hiệu ứng mô phỏng',
    'CAM027': 'Bám khóa chủ thể · Tiêu cự và khoảng cách cố định',
    'SC028': 'Minh họa một thời đoạn · Không phải tái dựng địa hình',
    'SC039': 'Bàn kính hiển vi · Đèn chiếu vùng đặt mẫu',
    'SC040': 'Bàn phân tích ánh sáng · Bố trí minh họa',
    'SC046': 'Cấu trúc Trái Đất · Mặt cắt không theo tỷ lệ',
    'SC051': 'Hai sao quay quanh khối tâm chung · Sơ đồ',
    'SC053': 'Quasar · Nguồn sáng từ vật chất bồi tụ',
    'SC054': 'Hệ minh họa · Không theo tỷ lệ hoặc dữ liệu đo',
    'SC056': 'Minh họa cụm sao cầu · Không phải ảnh quan sát',
    'CAM008': 'Trượt ngang trước khay mẫu · Tiêu cự cố định',
    **KPG_LABELS,
    **SPECTRA17_LABELS,
    **VT15_CLIMATE_LABELS,
    **HOLE_LABELS,
    **GEOLOGY13_LABELS,
    **TITAN_ATMO_LABELS,
    **TITAN_LABELS,
    **MARS08_LABELS,
    **BENNU_LABELS,
    **LENSING_LABELS,
    **INNER_LABELS,
    'EQ001': 'Minh họa · Nắp ống kính ở trạng thái mở',
    'EQ002': 'Minh họa · Gương và tấm chắn ở trạng thái triển khai',
    'EQ004': 'Minh họa · Trước khi tàu đổ bộ Huygens tách',
    'EQ005': 'Minh họa · Địa hình không phải ảnh chụp Sao Hỏa',
    'EQ006': 'Minh họa · Trước khi khoang mẫu tách để về Trái Đất',
    'AST007': 'Minh họa M87* · Không phải ảnh EHT',
    'AST008': 'Minh họa Sagittarius A* · Không phải ảnh EHT',
    'SC002': 'Vị trí tương đối · Không phải bản đồ quan sát',
    'SC003': 'Mô hình quỹ đạo định tính, không phải dữ liệu đo',
    'GFX004': 'Sơ đồ quỹ đạo · Không theo tỉ lệ và hướng quan sát thật',
    'CAM013': 'Bám theo Cassini · Minh họa, không theo dữ liệu bay thật',
    'CAM014': 'Bám theo sao trong mô hình, không phải ảnh quan sát',
    'AST029': 'Minh họa ứng viên · Không theo tỷ lệ',
    'BIO001': 'Giả thuyết về LUCA · Hình thái chưa biết',
    'AST015': 'Minh họa M31 · Không phải ảnh Hubble',
    'SC006': 'Minh họa M31 nhìn gần cạnh đĩa · Không phải ảnh Hubble',
    'SC005': 'Thời gian ánh sáng đến Trái Đất · Không theo tỉ lệ',
    'GFX001': 'Năm ánh sáng là đơn vị khoảng cách',
    'PL010': 'Bề mặt băng tổng hợp · Không phải ảnh viễn thám',
    'SC016': 'Vệt băng minh họa · Không định danh thành phần',
    'SC017': 'Đại dương giả định dưới băng · Không theo tỉ lệ',
    'GEO004': 'Mô hình lớp băng, nước và đá · Không theo tỉ lệ',
    'EQ003': 'Tàu minh họa · Không phải bản vẽ kỹ thuật',
    'CAM006': 'Dolly tiến thật trong cảnh · Không đổi tiêu cự',
    'SC001': 'Minh họa M87* · Không phải ảnh EHT',
    'SC057': 'Hai minh họa khác nhau, không phải ảnh quan sát',
    'EQ009': 'Cụm kính minh họa · Không phải bản dựng một trạm thật',
    'CAM010': 'Orbit cụm kính minh họa · Điểm nhìn cố định',
    'CAM030': 'Ảnh thử tổng hợp → mô hình · Không phải ảnh quan sát',
}


def component_id(key):
    if key not in NAMES:
        raise ValueError(f'ID không tồn tại: {key}')
    m = re.fullmatch(r'([A-Z]+)(\d+)', key)
    return m[1], int(m[2])


def label(stage, key):
    w,h = stage.w,stage.h
    doc = stage.draw
    margin = max(8,w//24)
    doc.rectangle((0,h*.817,w,h), fill=(7,15,28))
    doc.line((margin,h*.821,w-margin,h*.821), fill=(53,92,116),width=1)
    title = f'{key}  ·  {NAMES[key]}'
    size = max(10,w//27)
    while doc.textlength(title,font=font(size,True))>w-2*margin and size>8:
        size -= 1
    doc.text((margin,h*.847),title,font=font(size,True),fill=WHITE)
    note = SCIENCE_LABELS.get(key,'Minh họa khoa học · Không theo tỷ lệ')
    doc.text((margin,h*.931),note,font=font(max(8,w//43)),fill=ICE)


def draw_asset(prop, prefix, number):
    if prefix=='BIO' and number==4:
        filament(prop)
    elif prefix=='BIO' and number==26:
        microbe_shape(prop,'euk')
    elif prefix=='BIO' and number in AVES36_BUILDERS:
        AVES36_BUILDERS[number](prop)
    elif (prefix,number)==('FX',16):
        draw_ice_crystal(prop)
    elif (prefix,number)==('GEO',31):
        draw_striated_rock(prop)
    elif prefix=='BIO' and number in DEVONIAN29_BUILDERS:
        DEVONIAN29_BUILDERS[number](prop)
    elif (prefix,number)==('EQ',11):
        draw_ligo(prop)
    elif prefix=='BIO' and number in EDIACARA23_BUILDERS:
        EDIACARA23_BUILDERS[number](prop)
    elif (prefix,number)==('GEO',12):
        ediacara_fossil_variants(prop)
    elif (prefix,number)==('EQ',14):
        draw_photometer(prop)
    elif (prefix,number)==('BIO',53):
        triceratops(prop)
    elif (prefix,number)==('GEO',33):
        spectrometer(prop)
    elif prefix=='BIO' and number in WHALE19_BUILDERS:
        WHALE19_BUILDERS[number](prop)
    elif (prefix,number)==('GEO',13):
        whale_fossil_tray(prop)
    elif prefix=='PL' and number in TRAPPIST_OUTER_CONCEPTS:
        world_outer(prop,number)
    elif (prefix,number)==('PL',9):
        draw_moon(prop)
    elif prefix=='PL' and number in (16,17):
        draw_trappist(prop,number)
    elif (prefix,number)==('FX',11):
        draw_clouds(prop)
    elif (prefix,number)==('GEO',6):
        draw_dune_sample(prop)
    elif (prefix,number)==('GEO',9):
        stromatolite(prop)
    elif prefix=='GEO' and number in (1,7):
        (draw_sediment if number==1 else draw_crater)(prop)
    elif (prefix, number) in BENNU_BUILDERS:
        BENNU_BUILDERS[(prefix,number)](prop)
    elif (prefix, number)==('PL',11):
        draw_enceladus(prop)
    elif (prefix, number)==('FX',9):
        draw_plume_prop(prop)
    elif (prefix, number)==('GEO',5):
        draw_section_prop(prop)
    elif prefix=='EQ' and number in EXPEDITION_BUILDERS:
        EXPEDITION_BUILDERS[number](prop)
    elif prefix=='EQ' and number in GEAR_BUILDERS:
        GEAR_BUILDERS[number](prop)
    elif prefix=='PL' and 1<=number<=4:
        draw_planet(prop,number)
    elif prefix in ('PL','AST'):
        from assets.space import planet, astro
        (planet if prefix=='PL' else astro)(prop, number)
    elif prefix in ('EQ','GEO'):
        from assets.hardware import hardware, sample
        (hardware if prefix=='EQ' else sample)(prop,number)
    elif prefix=='BIO':
        from assets.biology import biology
        biology(prop,number)
    elif prefix=='FX':
        from assets.effects import effects
        effects(prop,number)
    else:
        raise ValueError(f'Chưa có renderer cho {prefix}')


def render(key, size=(448,252), time=.4):
    if key in ("AST027", "AST029", "AST030", "AST031", "AST032"):
        from assets.compact_objects_qa import render_plate
        return render_plate(key, size)
    if key in ("PL039", "PL040", "AST023", "AST024", "AST025"):
        from assets.space_gallery_qa import plate
        return plate(key, size)
    if key in ("PL034", "PL035", "PL036", "PL037", "PL038"):
        from assets.irregular_bodies_qa import portrait
        return portrait(key, size)
    if key in ('PL029', 'PL030', 'PL031', 'PL032', 'PL033'):
        from assets.icy_moons_qa import portrait
        return portrait(key, size)
    if key in ('PL007', 'PL008', 'PL026', 'PL027', 'PL028'):
        from assets.outer_worlds_qa import portrait
        return portrait(key, size)
    if key in ('AST003', 'AST013', 'AST016', 'AST021', 'AST022'):
        from assets.star_field_backlog_qa import scene
        return scene(int(key[3:]), size)
    if key in ('SC071', 'SC072', 'SC073', 'SC074', 'SC077'):
        from assets.paleo_landscape_qa import scene
        return scene(int(key[2:]), size)
    if key in ('SC061', 'SC062', 'SC063', 'SC064', 'SC065'):
        from assets.surface_backlog_qa import scene
        return scene(int(key[2:]), size)
    prefix, n = component_id(key)
    if prefix=='SC' and n in (46,51,53,54,56):
        from assets.astro_backlog_qa import scene
        im=scene(n,size)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if prefix=='SC' and n in (28,39,40):
        from assets.camera_lab2_qa import lab_scene
        im=lab_scene(n,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in TITLES_4750:
        return preview_4750(key,size,time)
    if key in TITLES_4546:
        return preview_4546(key, size, time)
    if key in LABELS_4445:
        return outer_image(key,size,time)
    if key in NOTES_4143:
        return image_4143(key, size, time)
    if key=='FX007':
        stage=atmosphere_limb(size,time)
        label(stage,key)
        return stage.image
    if key in CIVIL_ORBITER_LABELS:
        stage=orbiters_stage(n,size,time)
        label(stage,key)
        return stage.image
    if key in ('PL023','PL024','EQ012'):
        stage={'PL023':proxima_stage,'PL024':unknown_stage,'EQ012':radio_stage}[key](size,time)
        label(stage,key)
        return stage.image
    if key in INTERSTELLAR_LABELS:
        im=interstellar_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in SCALE_LABELS and prefix!='CAM':
        stage=scale_stage(key,size,time)
        label(stage,key)
        return stage.image
    if key in MICRO_LABELS and prefix!='CAM':
        stage=render_micro(key,size,time)
        label(stage,key)
        return stage.image
    if key in MAPS28_LABELS:
        im=maps28_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if prefix=='BIO' and n in AVES36_BUILDERS:
        stage=aves_portrait(n,size,time)
        label(stage,key)
        return stage.image
    if key in HOMININ39_LABELS:
        im=render_hominin(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in MERGER_LABELS:
        im=merger_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in ('FX016','GEO031','GFX027'):
        stage=snow26_standalone(key,size,time)
        label(stage,key)
        return stage.image
    if prefix=='BIO' and n in DEVONIAN29_BUILDERS:
        stage=devonian_plate(n,size,time)
        label(stage,key)
        return stage.image
    if key in OBS_LABELS and prefix!='CAM':
        stage=observation_stage(key,size,time)
        label(stage,key)
        return stage.image
    if key in NEUTRON_LABELS:
        im=neutron_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key=='EQ014':
        stage=transit_hardware(size,time)
        label(stage,key)
        return stage.image
    if key=='GFX009':
        stage=transit_curve(Stage(size,seed=2509,backdrop='board',time=time))
        label(stage,key)
        return stage.image
    if (prefix=='BIO' and n in EDIACARA23_BUILDERS) or key=='GEO012':
        stage=ediacara_plate(key,size,time)
        label(stage,key)
        return stage.image
    if key in EXHIBIT_LABELS and prefix!='CAM':
        stage=exhibit_stage(key,size,time)
        label(stage,key)
        return stage.image
    if key in SN_LABELS or key=='GFX016':
        im=supernova_image(key,size,time) if key in SN_LABELS else whale_limbs(size)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in TRAPPIST_OUTER_LABELS:
        stage=stage_for_outer(n,size,time)
        label(stage,key)
        return stage.image
    if (prefix=='BIO' and n in WHALE19_BUILDERS) or key=='GEO013':
        stage=whale_contrast(size,time) if key=='BIO020' else whale_plate(n,size,time)
        label(stage,key)
        return stage.image
    if key in MOON_HUBBLE_LABELS:
        im=moon_hubble_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key=='GFX025':
        stage=greenhouse_stage(size,time)
        label(stage,key)
        return stage.image
    if key in KPG_LABELS or key in ('GFX008','GFX010'):
        im=kpg_image(key,size,time) if key in KPG_LABELS else spectra_image(key,size)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in ('PL016','PL017'):
        stage=trappist_planet(n,size,time)
        label(stage,key)
        return stage.image
    if key in TRAPPIST_LABELS and prefix!='CAM':
        im=trappist_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in HOLE_LABELS:
        im=stellar_hole_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in ('FX011','GEO006'):
        stage=titan_atmo_static(key,size,time)
        label(stage,key)
        return stage.image
    if key=='GEO009':
        stage=specimen_stage(size,time)
        label(stage,key)
        return stage.image
    if key in STELLAR_LABELS and prefix!='CAM':
        im=stellar_view(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in LENSING_LABELS:
        im=lensing_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in ('GEO001','GEO007'):
        stage=mars08_standalone(key,size,time)
        label(stage,key)
        return stage.image
    if key in BENNU_LABELS and prefix not in ('SC','CAM'):
        stage=bennu_stage(key,size,time)
        label(stage,key)
        return stage.image
    if key in TITAN_LABELS:
        im=titan_view(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in REFERENCE_LABELS and prefix!='CAM':
        im=halo_view(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in EARLY_LABELS:
        im=early_universe_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in ENCELADUS_LABELS:
        stage=enceladus_stage(key,size,time)
        label(stage,key)
        return stage.image
    if prefix=='PL' and 1<=n<=4:
        stage=render_planet(n,size,time)
        label(stage,key)
        return stage.image
    if key in EXPEDITION_LABELS:
        stage=expedition_stage(n,size,time)
        label(stage,key)
        return stage.image
    if key in GEAR_IDS:
        stage=gear_stage(n,size,time)
        label(stage,key)
        return stage.image
    if key in GALAXY_LABELS and prefix!='CAM':
        im=disc_stage(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in GIANT_LABELS:
        im=giant_image(key,size,time)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if key in ('AST008','SC002','SC003'):
        from assets.sgr_a import draw_sgra, draw_context, populate_orbit
        q=Stage(size,eye=(.14,5.0,5.0),fov=37,seed=594,backdrop='space',time=time)
        if key=='SC003':
            populate_orbit(q,time)
        else:
            q.image=(draw_sgra if key=='AST008' else draw_context)(q.image)
            q.draw=ImageDraw.Draw(q.image)
        label(q,key)
        return q.image
    if key in ('PL010','SC016','SC017','GEO004'):
        from assets.europa import paint_ice, layer_diagram
        backdrop='space' if key=='PL010' else 'ice'
        sky=Stage(size,eye=(.21,1.45,6.9),seed=324,backdrop=backdrop,time=time)
        if key=='SC016':
            draw_asset(Prop(sky,(1.2,1.15,-6.0),.80),'PL',5)
            sky.finish()
        upgraded=paint_ice(sky.image,globe=key=='PL010') if key in ('PL010','SC016') else layer_diagram(sky.image,scene=key=='SC017')
        sky.image=upgraded
        sky.draw=ImageDraw.Draw(upgraded)
        label(sky,key)
        return upgraded
    if key in ('AST015','SC006'):
        from assets.andromeda import render_andromeda
        w,h=size
        sky=Stage(size,eye=(.2,1.05,8),seed=1531,backdrop='space',time=time)
        bright=render_andromeda(sky.image,scale=1.00 if key=='AST015' else 1.05)
        sky.image=bright
        sky.draw=ImageDraw.Draw(bright)
        if key=='SC006':
            sky.draw.text((w*.08,h*.10),'M31 · Andromeda',font=font(max(11,w//38),True),fill=WHITE)
            sky.draw.text((w*.08,h*.162),'Cách Trái Đất khoảng 2,5 triệu năm ánh sáng',font=font(max(8,w//55)),fill=ICE)
        label(sky,key)
        return bright
    if key in ('AST007','SC001'):
        from assets.m87 import overlay_ring
        w,h=size
        sky=Stage(size, eye=(.35,1.15,6.1),seed=74,backdrop='space',time=time)
        factor=.245 if key=='SC001' else .262
        im=overlay_ring(sky.image,w*.51,h*.405,min(w,h)*factor,phase=time*.45)
        sky.image=im
        sky.draw=ImageDraw.Draw(im)
        if key=='SC001' and w>=640:
            line=sky.draw
            line.line((w*.526,h*.4,w*.61,h*.46,w*.71,h*.46),fill=(178,203,224),width=max(1,w//640))
            line.text((w*.72,h*.436),'Bóng hố đen',font=font(w//51,True),fill=WHITE)
        label(sky,key)
        return im
    if key=='SC057':
        from assets.m87 import overlay_ring
        w,h=size
        sky=Stage(size,seed=392,backdrop='space',time=time)
        left=Stage((w//2,h),seed=390,backdrop='space',time=time)
        right=Stage((w-w//2,h),eye=(.45,2.4+1.42*time,6.9),seed=391,backdrop='space',time=time)
        illustrative=overlay_ring(left.image,left.w*.50,h*.375,min(h,left.w)*.25)
        sky.image.paste(illustrative,(0,0))
        from assets.space import disk
        disk(Prop(right),scale=1.01,jet=False,asymmetric=True)
        right.finish()
        sky.image.paste(right.image,(w//2,0))
        sky.draw.line((w//2,h*.11,w//2,h*.76),fill=(46,81,109))
        for x,title in ((w*.25,'Vòng sáng minh họa'),(w*.75,'Sơ đồ đĩa bồi tụ')):
            sky.draw.text((x,h*.69),title,font=font(max(10,w//48)),fill=WHITE,anchor='mm')
        label(sky,key)
        return sky.image
    if prefix=='CAM':
        from engine.camera import camera_image
        im=camera_image(n,time,size)
        label(SimpleNamespace(w=size[0],h=size[1],draw=ImageDraw.Draw(im)),key)
        return im
    if prefix=='SC':
        from scenes.sets import stage_for, draw_set
        stage=draw_set(stage_for(n,size,time),n)
        label(stage,key)
        return stage.image
    backdrop = 'space' if prefix in ('PL','AST','FX') else 'lab'
    eye = (3.2, 2, 7.1)
    if key=='EQ003':
        eye = (2.1,2.5,7.7)
    if key=='EQ009':
        eye = (2.6,1.72,6.85)
    if key in ('AST007','AST008','AST010','AST029','AST030'):
        eye = (.7,3.9,6.1)
    stage = Stage(size, eye=eye, seed=n+73, backdrop=backdrop, time=time, fov=30 if key=='EQ003' else 36)
    if prefix=='GFX':
        from assets.graphics import Board, diagram
        diagram(Board(stage.image),n)
    else:
        draw_asset(Prop(stage),prefix,n)
    stage.finish()
    label(stage,key)
    return stage.image
