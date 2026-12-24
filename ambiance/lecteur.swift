// Joue la piste de fond et les sons par-dessus. Une commande par ligne sur l'entrée standard :
//   piste <volume> <fichier> · fond <volume> <fichier> · silence · son <volume> <fichier>
//   ouverture <volume> <fichier> | <fichier de la piste, enchaîné sans blanc>
//   couleur <volume> <secondes> <fichier> · quitter   (0 seconde : dure jusqu'à « couper »)
//     avec <entrée> | <fichier> : l'entrée joue une fois, puis le fichier tourne en boucle
//   couper : éteint ambiance et sons en fondu, la piste continue
import AVFoundation

let moteur = AVAudioEngine()
let muet = CommandLine.arguments.contains("--muet")
let dureeFondu = 4.0
let pas = 0.05
// Une couleur pose la scène quelques secondes, puis la musique reprend.
let sortieCouleur = 3.0

final class Voix {
    let noeud = AVAudioPlayerNode()
    var cible: Float = 0
    var mourante = false
    var son: String?
    var fondu = dureeFondu
}

var piste: Voix?
var volumePiste: Float = 0
var fond: Voix?
var voix: [Voix] = []
var sonsEnCours = 0
var couleur: Voix?

func dire(_ texte: String) {
    print(texte)
    fflush(stdout)
}

func ouvrir(_ chemin: String) -> AVAudioFile? {
    do { return try AVAudioFile(forReading: URL(fileURLWithPath: chemin)) } catch {
        dire("ERREUR \(chemin) : \(error.localizedDescription)")
        return nil
    }
}

func ajouter(_ format: AVAudioFormat, volume: Float, depart: Float) -> Voix {
    let v = Voix()
    moteur.attach(v.noeud)
    moteur.connect(v.noeud, to: moteur.mainMixerNode, format: format)
    v.noeud.volume = depart
    v.cible = volume
    voix.append(v)
    return v
}

func demarrer() {
    guard !moteur.isRunning else { return }
    do { try moteur.start() } catch { dire("ERREUR moteur : \(error.localizedDescription)") }
}

func lirePiste(_ chemin: String, _ volume: Float, ouverture: String? = nil) {
    guard let f = ouvrir(chemin) else { return }
    let v = ajouter(f.processingFormat, volume: volume, depart: ouverture == nil ? 0 : volume)
    demarrer()
    if let ouverture, let o = ouvrir(ouverture) {
        if o.processingFormat == f.processingFormat {
            v.noeud.scheduleFile(o, at: nil, completionCallbackType: .dataPlayedBack) { _ in
                DispatchQueue.main.async { dire("fin de l'ouverture") }
            }
        } else {
            dire("ERREUR \(ouverture) : format différent de la piste, ouverture sautée")
        }
    }
    v.noeud.scheduleFile(f, at: nil)
    v.noeud.play()
    piste = v
    volumePiste = volume
    dire("piste \(chemin)")
}

func arreterFond() {
    fond?.cible = 0
    fond?.mourante = true
    fond = nil
}

func lireFond(_ chemin: String, _ volume: Float) {
    guard let f = ouvrir(chemin),
        let tampon = AVAudioPCMBuffer(
            pcmFormat: f.processingFormat, frameCapacity: AVAudioFrameCount(f.length)),
        (try? f.read(into: tampon)) != nil
    else { return }
    arreterFond()
    let v = ajouter(f.processingFormat, volume: volume, depart: 0)
    demarrer()
    v.noeud.scheduleBuffer(tampon, at: nil, options: .loops)
    v.noeud.play()
    fond = v
    dire("fond \(chemin)")
}

func baisserPiste() {
    sonsEnCours += 1
    piste?.fondu = 2
    piste?.cible = volumePiste * 0.75
}

func releverPiste() {
    sonsEnCours -= 1
    if sonsEnCours == 0 { piste?.cible = volumePiste }
}

func finirCouleur() {
    guard let v = couleur else { return }
    couleur = nil
    v.fondu = sortieCouleur
    v.cible = 0
    v.mourante = true
    releverPiste()
}

func lireCouleur(_ chemin: String, _ volume: Float, _ duree: Double, entree: String? = nil) {
    let meme = couleur?.son == chemin
    finirCouleur()
    if meme { return dire("arrêt \(chemin)") }
    guard let f = ouvrir(chemin),
        let tampon = AVAudioPCMBuffer(
            pcmFormat: f.processingFormat, frameCapacity: AVAudioFrameCount(f.length)),
        (try? f.read(into: tampon)) != nil
    else { return }
    let v = ajouter(f.processingFormat, volume: volume, depart: 0)
    v.son = chemin
    v.fondu = 1
    demarrer()
    baisserPiste()
    if let entree, let e = ouvrir(entree) {
        if e.processingFormat == f.processingFormat {
            v.noeud.scheduleFile(e, at: nil, completionCallbackType: .dataPlayedBack) { _ in
                DispatchQueue.main.async { if couleur === v { dire("fin de l'entrée") } }
            }
        } else {
            dire("ERREUR \(entree) : format différent, entrée sautée")
        }
    }
    v.noeud.scheduleBuffer(tampon, at: nil, options: .loops)
    v.noeud.play()
    couleur = v
    dire("couleur \(chemin)")
    guard duree > 0 else { return }
    DispatchQueue.main.asyncAfter(deadline: .now() + max(1, duree - sortieCouleur)) {
        if couleur === v {
            finirCouleur()
            dire("fin \(chemin)")
        }
    }
}

func arreterSons() {
    for v in voix where v.son != nil && v !== couleur {
        v.fondu = 2
        v.cible = 0
        v.mourante = true
    }
}

// Relancer un son qui joue l'arrête : une sirène de deux minutes doit pouvoir se taire.
func lireSon(_ chemin: String, _ volume: Float) {
    if voix.contains(where: { $0.son == chemin && !$0.mourante }) {
        arreterSons()
        dire("arrêt \(chemin)")
        return
    }
    guard let f = ouvrir(chemin) else { return }
    let v = ajouter(f.processingFormat, volume: volume, depart: volume)
    v.son = chemin
    demarrer()
    baisserPiste()
    v.noeud.scheduleFile(f, at: nil, completionCallbackType: .dataPlayedBack) { _ in
        DispatchQueue.main.async {
            v.mourante = true
            v.cible = 0
            v.noeud.volume = 0
            releverPiste()
            dire("fin \(chemin)")
        }
    }
    v.noeud.play()
    dire("son \(chemin)")
}

func executer(_ ligne: String) {
    let m = ligne.split(separator: " ", maxSplits: 2).map(String.init)
    switch (m.first, m.count) {
    case ("quitter", _): exit(0)
    case ("silence", _): arreterFond(); dire("silence")
    case ("couleur", 3):
        let reste = m[2].split(separator: " ", maxSplits: 1).map(String.init)
        guard reste.count == 2, let duree = Double(reste[0]) else { return dire("ERREUR commande : \(ligne)") }
        let sons = reste[1].components(separatedBy: " | ")
        lireCouleur(sons.last!, Float(m[1]) ?? 0.5, duree, entree: sons.count == 2 ? sons[0] : nil)
    case ("couper", _): finirCouleur(); arreterSons(); dire("coupé, la piste continue")
    case ("piste", 3): lirePiste(m[2], Float(m[1]) ?? 0.5)
    case ("ouverture", 3):
        let deux = m[2].components(separatedBy: " | ")
        guard deux.count == 2 else { return dire("ERREUR commande : \(ligne)") }
        lirePiste(deux[1], Float(m[1]) ?? 0.5, ouverture: deux[0])
    case ("fond", 3): lireFond(m[2], Float(m[1]) ?? 0.5)
    case ("son", 3): lireSon(m[2], Float(m[1]) ?? 0.8)
    default: dire("ERREUR commande : \(ligne)")
    }
}

moteur.mainMixerNode.outputVolume = muet ? 0 : 1

Timer.scheduledTimer(withTimeInterval: pas, repeats: true) { _ in
    for v in voix {
        let delta = Float(pas / v.fondu)
        let ecart = v.cible - v.noeud.volume
        v.noeud.volume = abs(ecart) <= delta ? v.cible : v.noeud.volume + (ecart > 0 ? delta : -delta)
    }
    for v in voix where v.mourante && v.noeud.volume == 0 {
        v.noeud.stop()
        moteur.detach(v.noeud)
    }
    voix.removeAll { $0.mourante && $0.noeud.volume == 0 }
}

// L'enceinte Bluetooth se déconnecte ou change de format : le moteur s'arrête, on le relance.
NotificationCenter.default.addObserver(
    forName: .AVAudioEngineConfigurationChange, object: moteur, queue: .main
) { _ in
    demarrer()
    voix.filter { !$0.mourante }.forEach { $0.noeud.play() }
    dire("sortie audio changée")
}

DispatchQueue.global().async {
    while let ligne = readLine() { DispatchQueue.main.async { executer(ligne) } }
    exit(0)
}
RunLoop.main.run()
