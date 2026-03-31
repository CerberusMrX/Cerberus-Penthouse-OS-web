use std::io::{self, Write};

struct CerberusDispatcher {
    version: String,
}

impl CerberusDispatcher {
    fn new() -> Self {
        Self {
            version: String::from("0.1.0-alpha"),
        }
    }

    fn dispatch(&self, command: &str) {
        println!("\n[Cerberus OS v{}] Dispatching: {}", self.version, command);
        // In a real system, this would call into the AI Core (Python bridge or C++)
        match command {
            "open project" => println!("Action: Mounting semantic workspace..."),
            "scan network" => println!("Action: Initializing AI security sensors..."),
            _ => println!("Action: Consult Cerebrum for complex intent..."),
        }
    }
}

fn main() {
    let dispatcher = CerberusDispatcher::new();
    println!("Cerberus Penthouse System Kernel Initialized.");
    
    loop {
        print!("cerberus > ");
        io::stdout().flush().unwrap();

        let mut input = String::new();
        io::stdin().read_line(&mut input).expect("Failed to read line");
        let input = input.trim();

        if input == "exit" || input == "quit" {
            break;
        }

        dispatcher.dispatch(input);
    }
}
